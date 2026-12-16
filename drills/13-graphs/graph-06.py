# id: graph-06
# title: Grid neighbours with a dirs tuple
# section: 13-graphs
# tags: grid, directions, neighbours
# gotcha: Loop over (dr, dc) pairs; add them to r and c, then check bounds before indexing.
# why: number of islands, flood fill, rotting oranges
dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
rows, cols = 3, 3
r, c = 0, 1
for dr, dc in dirs:
    nr, nc = r + dr, c + dc
    if 0 <= nr < rows and 0 <= nc < cols:
        print((nr, nc))
# expect:
# (1, 1)
# (0, 2)
# (0, 0)
