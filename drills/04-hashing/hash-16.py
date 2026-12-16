# id: hash-16
# title: defaultdict(set)
# section: 04-hashing
# tags: defaultdict, set, dedupe
# gotcha: defaultdict(set) groups unique values per key: use add, not append.
# why: valid sudoku, number of distinct islands, accounts merge
from collections import defaultdict
rows = defaultdict(set)
for r, v in [(0, 5), (0, 5), (0, 3), (1, 5)]:
    rows[r].add(v)
print({k: sorted(v) for k, v in rows.items()})
print(5 in rows[0], 7 in rows[1])
# expect:
# {0: [3, 5], 1: [5]}
# True False
