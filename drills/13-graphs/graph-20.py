# id: graph-20
# title: Cycle in undirected graph via DSU
# section: 13-graphs
# tags: union-find, cycle detection, undirected
# gotcha: An edge whose endpoints already share a root closes a cycle. That edge is the redundant one.
# why: redundant connection, graph valid tree
parent = list(range(4))
def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x
for a, b in [(0, 1), (1, 2), (2, 0), (2, 3)]:
    ra, rb = find(a), find(b)
    if ra == rb:
        print("cycle at", (a, b))
        break
    parent[rb] = ra
# expect:
# cycle at (2, 0)
