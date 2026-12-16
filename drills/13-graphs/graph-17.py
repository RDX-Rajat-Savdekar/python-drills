# id: graph-17
# title: Multi-source BFS
# section: 13-graphs
# tags: multi-source BFS, deque, init queue
# gotcha: Seed the queue with ALL sources at distance 0; waves then expand from every source at once.
# why: rotting oranges, walls and gates, 01 matrix
from collections import deque
grid = [[2, 1, 1], [1, 1, 0]]
q = deque((r, c) for r in range(2) for c in range(3) if grid[r][c] == 2)
minutes = 0
while q:
    for _ in range(len(q)):
        r, c = q.popleft()
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < 2 and 0 <= nc < 3 and grid[nr][nc] == 1:
                grid[nr][nc] = 2
                q.append((nr, nc))
    if q:
        minutes += 1
print(minutes)
# expect:
# 2
