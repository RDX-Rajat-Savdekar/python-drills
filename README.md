# Python Drills for Interviews

This is an exhaustive, approachable review of the Python you need for coding interviews. It covers the DSA patterns
and the Python behind LLD and code comprehension. Each **drill** is a tiny snippet with a tiny input. You dry-run it in
your head, predict the output, then check.

- **Practice in the browser:** [QBank · Python Drills](https://rdx-rajat-savdekar.github.io/QBank/pydrills). You can run each drill, predict its output and step through the dry run.
- **Watch:** [Python Drill for DSA](https://www.youtube.com/playlist?list=PLU0tIPU63wxI) on YouTube. There is one video per section; it starts with [01 Core I](https://youtu.be/vzr96U8BNAk).

## Sections
| Part | Sections |
|---|---|
| A · Python for DSA | 01 core · 02 strings · 03 lists · 04 hashing · 05 two pointers & sliding window · 06 stack · 07 queue/deque · 08 binary search · 09 heap · 10 linked list · 11 trees · 12 tries · 13 graphs · 14 intervals & sorting · 15 backtracking · 16 DP · 17 bits & math · 18 itertools/functools |
| B · Python for LLD | 19 classes · 20 dunder methods · 21 decorators · 22 inheritance & ABC/Protocol · 23 dataclass/Enum/typing · 24 iterators, generators, context managers, exceptions · 25 concurrency basics |

## Use it locally
```bash
python3 drills/01-core/core-01.py      # every drill is a plain runnable file
python3 tools/verify.py                # run all drills and check each output (CI-style)
python3 tools/verify.py 09-heap        # one section
python3 tools/export.py                # dist/drills.json (code, expected output, dry-run trace) for the web app
```
The drill format and writing rules are in [AUTHORING.md](AUTHORING.md). Drills target Python 3.12, the version
the browser runner uses.
