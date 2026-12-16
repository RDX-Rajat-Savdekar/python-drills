# id: itl-06
# title: combinations
# section: 18-itertools
# tags: combinations, order does not matter
# gotcha: combinations(x, r) keeps input order and never repeats an index; (1, 2) appears but (2, 1) does not.
# why: Combinations, Subsets, 3Sum (brute force)
from itertools import combinations
print(list(combinations([1, 2, 3, 4], 2)))
print(list(combinations("abc", 3)))
# expect:
# [(1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4)]
# [('a', 'b', 'c')]
