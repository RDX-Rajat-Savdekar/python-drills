# id: graph-14
# title: Level-by-level BFS
# section: 13-graphs
# tags: BFS levels, len(q), deque
# gotcha: Freeze len(q) before the inner loop, or the level size changes as you append.
# why: binary tree level order, word ladder, rotting oranges
from collections import deque
g = {0: [1, 2], 1: [3], 2: [3], 3: []}
q, seen, level = deque([0]), {0}, 0
while q:
    for _ in range(len(q)):
        u = q.popleft()
        for v in g[u]:
            if v not in seen:
                seen.add(v)
                q.append(v)
    level += 1
print(level)
# expect:
# 3
