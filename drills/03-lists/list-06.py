# id: list-06
# title: Correct 2D grid with a comprehension
# section: 03-lists
# tags: list, 2D, comprehension, grid
# gotcha: [[0]*n for _ in range(m)] builds m separate rows; this is how you create a grid.
# why: unique paths, edit distance, longest common subsequence, game of life
m, n = 2, 3
grid = [[0] * n for _ in range(m)]
grid[0][1] = 7
print(grid)
print(grid[0] is grid[1])
# expect:
# [[0, 7, 0], [0, 0, 0]]
# False
