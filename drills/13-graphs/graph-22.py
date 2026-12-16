# id: graph-22
# title: Topological sort with Kahn
# section: 13-graphs
# tags: indegree, deque, topological sort
# gotcha: Start from indegree 0, and decrement neighbours as you pop. If fewer than n are popped, there is a cycle.
# why: course schedule II, alien dictionary
from collections import deque
g = {0: [1, 2], 1: [3], 2: [3], 3: []}
indeg = {u: 0 for u in g}
for u in g:
    for v in g[u]:
        indeg[v] += 1
q = deque(u for u in g if indeg[u] == 0)
order = []
while q:
    u = q.popleft()
    order.append(u)
    for v in g[u]:
        indeg[v] -= 1
        if indeg[v] == 0:
            q.append(v)
print(order, len(order) == len(g))
# expect:
# [0, 1, 2, 3] True
