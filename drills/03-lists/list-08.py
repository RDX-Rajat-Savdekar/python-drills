# id: list-08
# title: Grid bounds check
# section: 03-lists
# tags: list, 2D, grid, bounds, negative index
# gotcha: A negative index does NOT raise IndexError; test 0 <= r < rows or you will silently wrap around.
# why: number of islands, flood fill, word search, rotting oranges
grid = [[1, 2], [3, 4]]
rows, cols = 2, 2
r, c = -1, 0
print(grid[r][c])
print(0 <= r < rows and 0 <= c < cols)
try:
    grid[2][0]
except IndexError as e:
    print("IndexError", e)
# expect:
# 3
# False
# IndexError list index out of range
