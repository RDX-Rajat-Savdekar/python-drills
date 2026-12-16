# id: hash-15
# title: defaultdict(list)
# section: 04-hashing
# tags: defaultdict, list, grouping
# gotcha: defaultdict(list) calls list() for a missing key, so d[k].append(x) works with no setup.
# why: group anagrams, accounts merge, graph adjacency, course schedule
from collections import defaultdict
g = defaultdict(list)
for a, b in [(1, 2), (1, 3), (2, 3)]:
    g[a].append(b)
print(dict(g))
print(g[9], 9 in g)
# expect:
# {1: [2, 3], 2: [3]}
# [] True
