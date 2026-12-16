# id: core-40
# title: zip(*matrix) transposes
# section: 01-core
# tags: zip, transpose, star
# gotcha: zip(*rows) pairs up the columns, but each column comes back as a tuple, not a list.
# why: Rotate Image, Transpose Matrix, Valid Sudoku columns
m = [[1, 2, 3], [4, 5, 6]]
print(list(zip(*m)))
print([list(col) for col in zip(*m)])
print([row[::-1] for row in zip(*m)])
# expect:
# [(1, 4), (2, 5), (3, 6)]
# [[1, 4], [2, 5], [3, 6]]
# [(4, 1), (5, 2), (6, 3)]
