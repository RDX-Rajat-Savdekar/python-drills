# id: list-09
# title: Visiting the four neighbours
# section: 03-lists
# tags: list, 2D, grid, directions, loops
# gotcha: Loop over (dr, dc) pairs and bounds-check each neighbour before reading it.
# why: number of islands, max area of island, pacific atlantic water flow
grid = [[1, 2], [3, 4]]
r, c = 0, 0
for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
    nr, nc = r + dr, c + dc
    if 0 <= nr < 2 and 0 <= nc < 2:
        print((nr, nc), grid[nr][nc])
# expect:
# (1, 0) 3
# (0, 1) 2
