# id: list-07
# title: Rows, cols and indexing a grid
# section: 03-lists
# tags: list, 2D, grid, len
# gotcha: grid[r][c]: row first. rows = len(grid), cols = len(grid[0]); check emptiness before grid[0].
# why: number of islands, rotate image, spiral matrix, word search
grid = [[1, 2, 3],
        [4, 5, 6]]
rows, cols = len(grid), len(grid[0])
print(rows, cols)
print(grid[1][2], grid[0][0], grid[-1][-1])
for r in range(rows):
    print(grid[r])
# expect:
# 2 3
# 6 1 6
# [1, 2, 3]
# [4, 5, 6]
