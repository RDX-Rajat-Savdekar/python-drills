# id: graph-05
# title: Build adjacency with range(n)
# section: 13-graphs
# tags: list of lists, isolated nodes
# gotcha: Isolated nodes are missing from a dict built from edges. [[]] * n would share one list.
# why: number of connected components, graph valid tree
n = 4
g = [[] for _ in range(n)]
for a, b in [(0, 1)]:
    g[a].append(b)
    g[b].append(a)
print(g)
bad = [[]] * 2
bad[0].append(7)
print(bad)
# expect:
# [[1], [0], [], []]
# [[7], [7]]
