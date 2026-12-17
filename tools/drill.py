"""Parse, run and trace drill files.

A drill is one runnable .py file under drills/<NN-section>/. The header is `# key: value` comment lines at the top;
the expected stdout is a trailing `# expect:` block (each line prefixed with `# `).
"""
from __future__ import annotations

import contextlib
import inspect
import io
import re
import sys
import types
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DRILLS = ROOT / "drills"
META_KEYS = ("id", "title", "section", "tags", "gotcha", "why", "level", "runs")
MAX_STEPS = 400


@dataclass
class Drill:
    path: Path
    meta: dict
    code: str               # the runnable body: header and expect block stripped
    expected: str
    first_line: int = 1     # line number of `code`'s first line in the file
    errors: list = field(default_factory=list)


def parse(path: Path) -> Drill:
    lines = path.read_text().splitlines()
    meta, i = {}, 0
    while i < len(lines) and lines[i].startswith("#"):
        m = re.match(r"#\s*(\w+):\s*(.*)$", lines[i])
        if m and m.group(1) in META_KEYS:
            meta[m.group(1)] = m.group(2).strip()
            i += 1
        else:
            break
    try:
        e = next(k for k in range(len(lines) - 1, -1, -1) if lines[k].strip() == "# expect:")
    except StopIteration:
        e = len(lines)
    body = lines[i:e]
    first = i + 1
    while body and not body[0].strip():
        body.pop(0)
        first += 1
    while body and not body[-1].strip():
        body.pop()
    exp = [re.sub(r"^# ?", "", l) for l in lines[e + 1:]]
    while exp and not exp[-1]:
        exp.pop()
    d = Drill(path, meta, "\n".join(body) + "\n", "\n".join(exp), first)
    for k in ("id", "title", "section", "gotcha"):
        if not meta.get(k):
            d.errors.append(f"missing header '# {k}:'")
    if e == len(lines):
        d.errors.append("missing '# expect:' block")
    if meta.get("id") and meta["id"] != path.stem:
        d.errors.append(f"id '{meta['id']}' != file name '{path.stem}'")
    if meta.get("section") and meta["section"] != path.parent.name:
        d.errors.append(f"section '{meta['section']}' != folder '{path.parent.name}'")
    return d


def all_drills(section: str | None = None) -> list[Drill]:
    out = []
    for p in sorted(DRILLS.glob("*/*.py")):
        if section and p.parent.name != section:
            continue
        out.append(parse(p))
    return out


def run(d: Drill) -> tuple[str, str | None]:
    """Run the drill body; return (stdout, error). Exceptions the drill shows on purpose must be caught in the drill."""
    buf = io.StringIO()
    g = {"__name__": "__main__"}
    limit = sys.getrecursionlimit()  # drills may change it; isolate each run
    try:
        with contextlib.redirect_stdout(buf):
            exec(compile(d.code, f"<{d.meta.get('id', d.path.stem)}>", "exec"), g)
    except BaseException as ex:  # noqa: BLE001
        return buf.getvalue(), f"{type(ex).__name__}: {ex}"
    finally:
        sys.setrecursionlimit(limit)
    return buf.getvalue(), None


_ADDR_OBJ = re.compile(r"<(?:[\w.]+\.)?(\w+) object at 0x[0-9a-f]+>")
MAX_REPR = 160  # the video template abbreviates with balanced brackets; keep enough to do it well
MAX_OBJ_REPR = 140


def _default_repr(v) -> bool:
    """True when v is an instance of a drill's own class printing as <__main__.Cls object at 0x...>."""
    return type(v).__repr__ is object.__repr__ and not isinstance(v, type) and type(v).__module__ == "__main__"


# stdlib reprs that carry addresses or thread ids: make them short and the same on every run
_TIDY = [
    (re.compile(r"<(locked|unlocked) _thread\.(R?[Ll]ock) object[^>]*>"), lambda m: f"<{m[2][0].upper() + m[2][1:]} {m[1]}>"),
    (re.compile(r"<Thread\(Thread-\d+(?: \(([\w<>]+)\))?, (\w+)[^>]*>"), lambda m: f"<Thread {m[1] + ' ' if m[1] else ''}{m[2]}>"),
    (re.compile(r"<Condition\(<[^>]*>, \d+\)>"), lambda m: "<Condition>"),
    (re.compile(r"<threading\.(\w+) at 0x[0-9a-f]+: ([^>]*)>"), lambda m: f"<{m[1]} {m[2]}>"),
    (_ADDR_OBJ, lambda m: f"<{m[1]}>"),
    (re.compile(r" at 0x[0-9a-f]+"), lambda m: ""),
]


def _tidy(r: str) -> str:
    for rx, f in _TIDY:
        r = rx.sub(f, r)
    return r


def _short(v) -> str:
    """repr for a value inside an object: nested custom objects become <Cls>, never addresses."""
    if _default_repr(v):
        return f"<{type(v).__name__}>"
    try:
        r = repr(v)
    except Exception:  # noqa: BLE001
        return f"<{type(v).__name__}>"
    return _tidy(r)


def _fields(pairs, head: str) -> str:
    """Cls(a=1, b='x'), cut at whole fields with ', ...' so the text stays balanced."""
    parts = [f"{k}={_short(x)}" for k, x in pairs]
    out = f"{head}({', '.join(parts)})"
    while len(out) > MAX_OBJ_REPR and parts:
        parts.pop()
        out = f"{head}({', '.join(parts + ['...'])})"
    return out


def _obj_repr(v) -> str | None:
    """Readable, deterministic form of an instance with the default repr: Dog(name='Rex', age=3), shallow."""
    d = getattr(v, "__dict__", None)
    if d is None:
        slots = [s for c in type(v).__mro__ for s in getattr(c, "__slots__", ()) if isinstance(s, str)]
        d = {s: getattr(v, s) for s in slots if hasattr(v, s)}
    return _fields([(k, x) for k, x in d.items() if not k.startswith("__")], type(v).__name__)


def _class_repr(c: type) -> str | None:
    """class Dog(species='canis'): a user class's data attributes (class-vs-instance drills). None if it has none."""
    import dataclasses
    import enum
    if c.__module__ != "__main__" or issubclass(c, (enum.Enum, tuple, dict)) or dataclasses.is_dataclass(c):
        return None
    if getattr(c, "_is_protocol", False):
        return None
    data = [(k, x) for k, x in vars(c).items()
            if not k.startswith("_") and not callable(x)
            and not isinstance(x, (staticmethod, classmethod, property, types.MemberDescriptorType, types.GetSetDescriptorType))]
    return _fields(data, f"class {c.__name__}") if data else None


def _ids(frame, reg: dict) -> dict:
    """Stable object numbers (1, 2, ... in first-seen order) for instance variables, so a viewer can tell one object
    from another without memory addresses. `reg` holds id -> (n, obj); keeping obj alive stops id reuse."""
    out = {}
    for k, v in frame.f_locals.items():
        if k.startswith("__") or not _default_repr(v):
            continue
        if id(v) not in reg:
            reg[id(v)] = (len(reg) + 1, v)
        out[k] = reg[id(v)][0]
    return out


def _snap(frame) -> dict:
    out = {}
    for k, v in frame.f_locals.items():
        if k.startswith("__") or isinstance(v, (types.ModuleType, types.FunctionType, types.BuiltinFunctionType)):
            continue
        if isinstance(v, type):
            r = _class_repr(v)
            if r is not None:
                out[k] = r
            continue
        try:
            r = _obj_repr(v) if _default_repr(v) else _tidy(repr(v))
        except Exception:  # noqa: BLE001
            r = f"<{type(v).__name__}>"
        limit = MAX_OBJ_REPR if _default_repr(v) else MAX_REPR
        out[k] = r if len(r) <= limit else r[:limit - 3] + "..."
    return out


def trace(d: Drill) -> list[dict]:
    """Per executed line: {line (1-based in code), fn, vars (repr), out (stdout so far)}.
    Each step records the state BEFORE the line runs plus, at the end, a final step with the end state."""
    fname = f"<{d.meta.get('id', d.path.stem)}>"
    steps: list[dict] = []
    buf = io.StringIO()
    reg: dict = {}

    def tracer(frame, event, arg):
        if frame.f_code.co_filename != fname:
            return None
        if event in ("line", "return") and len(steps) < MAX_STEPS:
            step = {"line": frame.f_lineno, "fn": frame.f_code.co_name, "event": event,
                    "vars": _snap(frame), "out": buf.getvalue()}
            ids = _ids(frame, reg)
            if ids:
                step["ids"] = ids
            # a generator frame "returns" at every yield, with the yielded value (None when it finishes)
            if event == "return" and frame.f_code.co_flags & inspect.CO_GENERATOR and arg is not None:
                step["yield"] = _short(arg)
            steps.append(step)
        return tracer

    g = {"__name__": "__main__"}
    limit = sys.getrecursionlimit()
    code = compile(d.code, fname, "exec")
    with contextlib.redirect_stdout(buf):
        sys.settrace(tracer)
        try:
            exec(code, g)
        except BaseException as ex:  # noqa: BLE001
            steps.append({"line": None, "fn": "<module>", "event": "error", "vars": {}, "out": buf.getvalue(),
                          "error": f"{type(ex).__name__}: {ex}"})
        finally:
            sys.settrace(None)
            sys.setrecursionlimit(limit)
    return steps
