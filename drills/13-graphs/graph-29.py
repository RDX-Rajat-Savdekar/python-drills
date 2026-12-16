# id: graph-29
# title: Cloning with an old-to-new dict
# section: 13-graphs
# tags: dict, memo, clone, reference
# gotcha: Map old node to new node BEFORE recursing, so cycles reuse the copy instead of looping.
# why: clone graph, copy list with random pointer
g = {1: [2], 2: [1]}
clone = {}
def copy(u):
    if u in clone:
        return clone[u]
    clone[u] = []
    for v in g[u]:
        clone[u].append(copy(v))
    return clone[u]
c = copy(1)
print(clone[1][0] is clone[2], clone[2][0] is clone[1])
# expect:
# True True
