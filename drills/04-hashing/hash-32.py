# id: hash-32
# title: Tuples as dict keys
# section: 04-hashing
# tags: dict, tuple, key, grid
# gotcha: A tuple key works if all its items are hashable; convert a list with tuple(). Great for (row, col).
# why: number of islands, game of life, valid sudoku, word search
d = {}
d[(0, 1)] = "wall"
d[(2, 3)] = "open"
print(d[(0, 1)], (2, 3) in d, (9, 9) in d)
print({tuple([1, 2]): 5})
seen = {(0, 0)}
print((0, 0) in seen)
# expect:
# wall True False
# {(1, 2): 5}
# True
