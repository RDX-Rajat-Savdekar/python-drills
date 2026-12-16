# id: itl-17
# title: itertools results are one-shot
# section: 18-itertools
# tags: iterator, exhausted, list
# gotcha: Iterators from itertools empty after one pass; wrap in list() if you need to loop twice.
# why: Permutations, Subsets, Combination Sum
from itertools import combinations
c = combinations([1, 2, 3], 2)
print(len(list(c)))
print(len(list(c)))
# expect:
# 3
# 0
