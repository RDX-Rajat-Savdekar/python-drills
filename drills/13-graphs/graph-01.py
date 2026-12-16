# id: graph-01
# title: Adjacency list from edge list
# section: 13-graphs
# tags: defaultdict, adjacency list, undirected
# gotcha: Undirected needs TWO appends per edge, one for each direction.
# why: clone graph, number of provinces, graph valid tree
from collections import defaultdict
edges = [(0, 1), (0, 2), (1, 2)]
g = defaultdict(list)
for a, b in edges:
    g[a].append(b)
    g[b].append(a)
print(dict(g))
# expect:
# {0: [1, 2], 1: [0, 2], 2: [0, 1]}
