# id: graph-21
# title: Count components with union-find
# section: 13-graphs
# tags: union-find, components, counter
# gotcha: Start with n components and subtract one on every successful union.
# why: number of connected components, number of provinces
parent = list(range(5))
def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x
comps = 5
for a, b in [(0, 1), (1, 2), (3, 4), (0, 2)]:
    ra, rb = find(a), find(b)
    if ra != rb:
        parent[rb] = ra
        comps -= 1
print(comps)
# expect:
# 2
