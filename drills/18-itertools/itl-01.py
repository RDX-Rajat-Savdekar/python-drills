# id: itl-01
# title: accumulate: prefix sums
# section: 18-itertools
# tags: itertools, accumulate, prefix sum
# gotcha: accumulate returns an iterator, so wrap it in list(); the first output equals the first input.
# why: Range Sum Query, Subarray Sum Equals K, Product of Array Except Self
from itertools import accumulate
nums = [3, 1, 4, 1]
print(list(accumulate(nums)))
print([0] + list(accumulate(nums)))
# expect:
# [3, 4, 8, 9]
# [0, 3, 4, 8, 9]
