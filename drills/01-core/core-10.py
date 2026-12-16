# id: core-10
# title: Shallow copy shares inner lists
# section: 01-core
# tags: copy, shallow, nested
# gotcha: A shallow copy duplicates only the outer list; inner lists stay shared.
# why: Rotate Image, Game of Life, Set Matrix Zeroes
grid = [[1, 2], [3, 4]]
c = grid.copy()
c[0][0] = 99
print(grid)
c.append([5])
print(grid)
# expect:
# [[99, 2], [3, 4]]
# [[99, 2], [3, 4]]
