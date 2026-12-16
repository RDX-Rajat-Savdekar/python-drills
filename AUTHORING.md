# Writing a drill

A drill teaches ONE piece of Python by running it on a tiny input. The reader should be able to dry-run it in their head
in under a minute. Scope: what DSA and LLD interviews need (NeetCode 250 is the yardstick). Nothing exotic.

## File
`drills/<NN-section>/<id>.py`, where `id` = `<short-section>-<NN>` (e.g. `heap-04`), numbered in teaching order.
Each section folder has a `README.md`: line 1 `# Title`, then a 1–3 line blurb.

```python
# id: heap-04
# title: Max-heap by negating
# section: 09-heap
# tags: heapq, negation, max-heap
# gotcha: heapq is a MIN-heap only. Negate on push AND on pop.
# why: kth largest, top k frequent, last stone weight
# level: core
import heapq

nums = [3, 1, 4]
h = [-x for x in nums]
heapq.heapify(h)
top = -heapq.heappop(h)
print(top)
# expect:
# 4
```

## Rules
- **Header keys:** id, title, section and gotcha are required. tags, why, level and runs are optional; level is `core` (default) or `extra` (deeper/optional); `runs: local` marks drills the browser can't run (threads).
  - `title`: what it shows, in ≤ 6 words, plain English.
  - `gotcha`: the one thing people get wrong, a full sentence of ≤ 20 words.
  - `why`: which interview problems use it (2–4 NeetCode-style names), or for LLD drills where it shows up in real code.
- **Body:** 3–10 lines, tiny literal input, plain variable names, no functions unless the drill is ABOUT functions.
  `print` the result(s) the reader should predict. Prefer printing 1–3 lines.
- **Errors on purpose:** catch them and print, e.g. `except KeyError as e: print("KeyError", e)`. A drill must never crash.
- **Deterministic:** no randomness, time, hashing order of sets of strings (print `sorted(s)`), or memory addresses (no `id()` values).
- **Python 3.12 compatible:** QBank runs Pyodide 0.27 = Python 3.12, so no 3.13+ syntax or APIs.
- **One idea per drill.** If you want to show two behaviours, make two drills. Contrast drills ("A vs B") are welcome.
- **Exhaustive within scope.** Cover every interview-relevant behaviour of the section, including the common traps.
- **Check:** `python3 tools/verify.py <section>` must say all pass. Then `uv run --python 3.12 tools/verify.py <section>`.
