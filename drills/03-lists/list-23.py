# id: list-23
# title: Tuple and list comparison order
# section: 03-lists
# tags: tuple, list, compare, lexicographic
# gotcha: Sequences compare element by element from the left; the first difference decides, shorter wins ties.
# why: merge intervals, heap with tie-breaks, min/max with tuples, largest number
print((1, 5) < (2, 0), (1, 5) < (1, 6), (1, 5) < (1, 5, 0))
print([1, 2] < [1, 3], [2] > [1, 9, 9])
print(max([(1, "b"), (1, "a"), (0, "z")]))
# expect:
# True True True
# True True
# (1, 'b')
