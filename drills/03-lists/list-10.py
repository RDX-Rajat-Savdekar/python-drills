# id: list-10
# title: Transpose a matrix with zip
# section: 03-lists
# tags: list, 2D, zip, transpose, unpack
# gotcha: zip(*grid) turns rows into columns; each column comes back as a tuple, so wrap with list.
# why: rotate image, transpose matrix, valid sudoku
grid = [[1, 2, 3], [4, 5, 6]]
print(list(zip(*grid)))
print([list(col) for col in zip(*grid)])
print([row[::-1] for row in grid])
# expect:
# [(1, 4), (2, 5), (3, 6)]
# [[1, 4], [2, 5], [3, 6]]
# [[3, 2, 1], [6, 5, 4]]
