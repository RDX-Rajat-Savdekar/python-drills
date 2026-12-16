# id: core-59
# title: 2D grid with a comprehension
# section: 01-core
# tags: comprehension, matrix, grid
# gotcha: Build a grid with [[0] * cols for _ in range(rows)]; [[0] * cols] * rows repeats ONE row object.
# why: Unique Paths, Edit Distance, Longest Common Subsequence, Number of Islands
rows, cols = 2, 3
bad = [[0] * cols] * rows
bad[0][0] = 1
print(bad)
good = [[0] * cols for _ in range(rows)]
good[0][0] = 1
print(good)
# expect:
# [[1, 0, 0], [1, 0, 0]]
# [[1, 0, 0], [0, 0, 0]]
