# id: core-58
# title: Nested comprehension order
# section: 01-core
# tags: comprehension, nested, flatten
# gotcha: Multiple for clauses in a comprehension read in the same order as nested for statements.
# why: Rotate Image, Spiral Matrix, Flatten, Letter Combinations
grid = [[1, 2], [3, 4]]
print([x for row in grid for x in row])
print([[x * 2 for x in row] for row in grid])
print([(a, b) for a in "ab" for b in (1, 2)])
# expect:
# [1, 2, 3, 4]
# [[2, 4], [6, 8]]
# [('a', 1), ('a', 2), ('b', 1), ('b', 2)]
