# id: graph-11
# title: Recursive DFS on adjacency
# section: 13-graphs
# tags: recursion, DFS, visited
# gotcha: Add to visited BEFORE recursing into neighbours, or cycles recurse forever.
# why: clone graph, number of provinces, all paths source to target
g = {0: [1, 2], 1: [3], 2: [3], 3: []}
visited = set()
order = []
def dfs(u):
    visited.add(u)
    order.append(u)
    for v in g[u]:
        if v not in visited:
            dfs(v)
dfs(0)
print(order)
# expect:
# [0, 1, 3, 2]
