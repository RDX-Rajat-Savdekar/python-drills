# id: graph-30
# title: Reverse a graph's edges
# section: 13-graphs
# tags: reverse graph, defaultdict, edge flip
# gotcha: Build a second adjacency by swapping each (a, b) to (b, a). Handy for 'who depends on me'.
# why: find eventual safe states, course schedule
# level: extra
from collections import defaultdict
edges = [(0, 1), (1, 2), (0, 2)]
fwd, rev = defaultdict(list), defaultdict(list)
for a, b in edges:
    fwd[a].append(b)
    rev[b].append(a)
print(dict(rev))
# expect:
# {1: [0], 2: [1, 0]}
