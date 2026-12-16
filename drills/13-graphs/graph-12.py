# id: graph-12
# title: Iterative DFS with a stack
# section: 13-graphs
# tags: stack, iterative DFS, order
# gotcha: A stack pops the LAST neighbour first, so visit order differs from recursive DFS.
# why: number of islands, clone graph
g = {0: [1, 2], 1: [3], 2: [3], 3: []}
stack, seen, order = [0], {0}, []
while stack:
    u = stack.pop()
    order.append(u)
    for v in g[u]:
        if v not in seen:
            seen.add(v)
            stack.append(v)
print(order)
# expect:
# [0, 2, 3, 1]
