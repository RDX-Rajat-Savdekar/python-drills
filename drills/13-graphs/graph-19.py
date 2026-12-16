# id: graph-19
# title: Union by rank
# section: 13-graphs
# tags: union by rank, union-find, bool return
# gotcha: Attach the shorter tree under the taller one. Return False when both ends already share a root.
# why: redundant connection, graph valid tree, connected components
parent = list(range(4))
rank = [0] * 4
def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x
def union(a, b):
    ra, rb = find(a), find(b)
    if ra == rb:
        return False
    if rank[ra] < rank[rb]:
        ra, rb = rb, ra
    parent[rb] = ra
    if rank[ra] == rank[rb]:
        rank[ra] += 1
    return True
print(union(0, 1), union(2, 3), union(1, 0))
print(find(1) == find(0), find(0) == find(2))
# expect:
# True True False
# True False
