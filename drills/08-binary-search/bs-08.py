# id: bs-08
# title: bisect_left
# section: 08-binary-search
# tags: bisect, bisect_left
# gotcha: bisect_left returns the first index where x could be inserted. It never raises when x is missing.
# why: search insert position, find first and last position
from bisect import bisect_left
nums = [1, 3, 3, 5]
print(bisect_left(nums, 3))
print(bisect_left(nums, 4), bisect_left(nums, 0), bisect_left(nums, 9))
# expect:
# 1
# 3 0 4
