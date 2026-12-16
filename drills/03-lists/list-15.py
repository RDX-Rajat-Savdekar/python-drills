# id: list-15
# title: Shallow copy of nested lists
# section: 03-lists
# tags: list, copy, deepcopy, nested
# gotcha: copy() duplicates only the outer list; inner lists are shared. Rebuild rows to copy a grid.
# why: game of life, rotate image, copy list with random pointer, clone graph
g = [[1, 2], [3, 4]]
shallow = g.copy()
real = [row[:] for row in g]
g[0][0] = 99
print(shallow[0][0], real[0][0])
# expect:
# 99 1
