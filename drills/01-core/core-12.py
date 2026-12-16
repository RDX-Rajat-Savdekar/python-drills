# id: core-12
# title: Copy rows with a comprehension
# section: 01-core
# tags: copy, comprehension, matrix
# gotcha: [row[:] for row in grid] is the cheap interview deep copy for a 2D grid of numbers.
# why: Game of Life, Rotting Oranges, Set Matrix Zeroes
grid = [[1, 2], [3, 4]]
c = [row[:] for row in grid]
c[1][1] = 0
print(grid)
print(c)
# expect:
# [[1, 2], [3, 4]]
# [[1, 2], [3, 0]]
