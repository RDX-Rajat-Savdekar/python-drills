# id: graph-25
# title: Visited set misses directed cycles
# section: 13-graphs
# tags: DFS, false positive, diamond
# gotcha: Reaching an already-visited node is fine in a directed diamond. It only counts if it is on the path.
# why: course schedule
g = {0: [1, 2], 1: [3], 2: [3], 3: []}
seen = set()
def naive(u):
    if u in seen:
        return True      # wrongly calls it a cycle
    seen.add(u)
    return any(naive(v) for v in g[u])
print(naive(0), "but the graph has no cycle")
# expect:
# True but the graph has no cycle
