"""Run every drill and check its stdout against the `# expect:` block.

    python3 tools/verify.py            # all
    python3 tools/verify.py 09-heap    # one section
Exit code 1 if any drill fails.
"""
import sys
from collections import Counter

from drill import all_drills, run


def main() -> int:
    section = sys.argv[1] if len(sys.argv) > 1 else None
    drills = all_drills(section)
    bad, ids = 0, Counter(d.meta.get("id") for d in drills)
    for d in drills:
        problems = list(d.errors)
        if ids[d.meta.get("id")] > 1:
            problems.append("duplicate id")
        out, err = run(d)
        if err:
            problems.append(f"raised {err}")
        if out.rstrip("\n") != d.expected:
            problems.append("output differs\n      expected: " + repr(d.expected) + "\n      got:      " + repr(out.rstrip("\n")))
        if problems:
            bad += 1
            print(f"FAIL {d.path.relative_to(d.path.parents[2])}")
            for p in problems:
                print("    - " + p)
    print(f"{len(drills) - bad}/{len(drills)} drills pass")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
