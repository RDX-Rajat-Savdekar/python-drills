# id: graph-18
# title: Union-Find: find with compression
# section: 13-graphs
# tags: union-find, path compression, parent list
# gotcha: Point nodes straight at the root while finding it, so later finds are nearly O(1).
# why: redundant connection, number of provinces, accounts merge
parent = [0, 0, 1, 2]        # chain 3 -> 2 -> 1 -> 0
def find(x):
    if parent[x] != x:
        parent[x] = find(parent[x])
    return parent[x]
print(find(3))
print(parent)
# expect:
# 0
# [0, 0, 0, 0]
