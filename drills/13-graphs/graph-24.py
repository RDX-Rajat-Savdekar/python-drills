# id: graph-24
# title: Directed cycle with 3 colours
# section: 13-graphs
# tags: DFS, cycle detection, directed, colours
# gotcha: A plain visited set is not enough: only an edge to a node still ON the path is a cycle.
# why: course schedule, course schedule II
g = {0: [1], 1: [2], 2: [0]}
state = {}                      # 1 = on path, 2 = done
def has_cycle(u):
    if state.get(u) == 1:
        return True
    if state.get(u) == 2:
        return False
    state[u] = 1
    if any(has_cycle(v) for v in g[u]):
        return True
    state[u] = 2
    return False
print(has_cycle(0))
# expect:
# True
