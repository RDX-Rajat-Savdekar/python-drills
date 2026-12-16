# id: graph-15
# title: Mark visited on push, not pop
# section: 13-graphs
# tags: BFS, visited timing, duplicates
# gotcha: Mark visited when you enqueue. Marking on pop lets one node enter the queue many times.
# why: shortest path in binary matrix, word ladder
from collections import deque
g = {0: [1, 2], 1: [3], 2: [3], 3: []}
q, seen, pushes = deque([0]), set(), 0
while q:
    u = q.popleft()
    if u in seen:
        continue
    seen.add(u)
    for v in g[u]:
        q.append(v)
        pushes += 1
print(pushes, "pushes for 3 new nodes")
# expect:
# 4 pushes for 3 new nodes
