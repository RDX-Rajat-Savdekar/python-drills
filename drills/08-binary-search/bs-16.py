# id: bs-16
# title: Flat index to row and col
# section: 08-binary-search
# tags: divmod, 2D matrix
# gotcha: Treat the matrix as one sorted list: row, col = divmod(i, cols). Do not mix up rows and cols.
# why: search a 2D matrix
m = [[1, 3, 5], [7, 9, 11]]
cols = len(m[0])
i = 4
row, col = divmod(i, cols)
print(row, col, m[row][col])
# expect:
# 1 1 9
