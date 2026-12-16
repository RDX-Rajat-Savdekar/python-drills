# id: intv-14
# title: Comparator returns a number, not bool
# section: 14-intervals-sorting
# tags: comparator, cmp_to_key, bool trap
# gotcha: Returning True/False from a cmp function breaks sorting. Return -1, 0 or 1 (or a subtraction).
# why: largest number, custom comparators
# level: extra
from functools import cmp_to_key
nums = [3, 1, 2]
print(sorted(nums, key=cmp_to_key(lambda a, b: a > b)))
print(sorted(nums, key=cmp_to_key(lambda a, b: a - b)))
# expect:
# [3, 1, 2]
# [1, 2, 3]
