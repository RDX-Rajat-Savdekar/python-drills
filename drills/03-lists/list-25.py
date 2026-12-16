# id: list-25
# title: Lists inside lists: membership
# section: 03-lists
# tags: list, in, nested, 2D
# gotcha: x in outer checks each ELEMENT for equality, so a whole inner list must match; scalars don't.
# why: valid sudoku, find if path exists, subsets with duplicates
res = [[1, 2], [3]]
print([1, 2] in res, [2, 1] in res, 1 in res)
res.append([3])
print(res.count([3]))
print([1, 2] in [tuple([1, 2])])
# expect:
# True False False
# 2
# False
