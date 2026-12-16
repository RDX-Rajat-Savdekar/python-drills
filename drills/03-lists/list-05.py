# id: list-05
# title: The [[0]*n]*m aliasing trap
# section: 03-lists
# tags: list, 2D, alias, trap
# gotcha: [[0]*n]*m copies the SAME row m times; changing one cell changes every row.
# why: unique paths, set matrix zeroes, number of islands, edit distance
grid = [[0] * 3] * 2
grid[0][1] = 7
print(grid)
print(grid[0] is grid[1])
# expect:
# [[0, 7, 0], [0, 7, 0]]
# True
