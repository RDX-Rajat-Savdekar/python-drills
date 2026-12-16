# id: itl-10
# title: pairwise (3.10+)
# section: 18-itertools
# tags: pairwise, adjacent, sliding window of 2
# gotcha: pairwise yields overlapping neighbours (a, b), (b, c); an input of length 1 yields nothing.
# why: Merge Intervals, Valid Mountain Array, Maximum Gap
from itertools import pairwise
nums = [1, 3, 6, 10]
print(list(pairwise(nums)))
print([b - a for a, b in pairwise(nums)])
# expect:
# [(1, 3), (3, 6), (6, 10)]
# [2, 3, 4]
