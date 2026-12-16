"""Parse, run and trace drill files.

A drill is one runnable .py file under drills/<NN-section>/. The header is `# key: value` comment lines at the top;
the expected stdout is a trailing `# expect:` block (each line prefixed with `# `).
"""
from __future__ import annotations

import contextlib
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


def _snap(frame) -> dict:
    out = {}
    for k, v in frame.f_locals.items():
        if k.startswith("__") or isinstance(v, (types.ModuleType, types.FunctionType, type, types.BuiltinFunctionType)):
            continue
        try:
            r = repr(v)
        except Exception:  # noqa: BLE001
            r = f"<{type(v).__name__}>"
        out[k] = r if len(r) <= 80 else r[:77] + "..."
    return out


def trace(d: Drill) -> list[dict]:
    """Per executed line: {line (1-based in code), fn, vars (repr), out (stdout so far)}.
    Each step records the state BEFORE the line runs plus, at the end, a final step with the end state."""
    fname = f"<{d.meta.get('id', d.path.stem)}>"
    steps: list[dict] = []
    buf = io.StringIO()

    def tracer(frame, event, arg):
        if frame.f_code.co_filename != fname:
            return None
        if event in ("line", "return") and len(steps) < MAX_STEPS:
            steps.append({"line": frame.f_lineno, "fn": frame.f_code.co_name, "event": event,
                          "vars": _snap(frame), "out": buf.getvalue()})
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
