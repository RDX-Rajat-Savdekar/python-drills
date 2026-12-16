# id: graph-13
# title: BFS shortest path in a grid
# section: 13-graphs
# tags: deque, BFS, shortest path, grid
# gotcha: BFS gives the shortest path only on unweighted graphs. Store the distance with each cell.
# why: shortest path in binary matrix, rotting oranges, 01 matrix
from collections import deque
grid = ["..#", "#..", "..."]
q = deque([(0, 0, 0)])
seen = {(0, 0)}
while q:
    r, c, d = q.popleft()
    if (r, c) == (2, 2):
        print(d)
        break
    for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        nr, nc = r + dr, c + dc
        if 0 <= nr < 3 and 0 <= nc < 3 and grid[nr][nc] == "." and (nr, nc) not in seen:
            seen.add((nr, nc))
            q.append((nr, nc, d + 1))
# expect:
# 4
