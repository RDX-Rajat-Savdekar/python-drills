# id: bs-09
# title: bisect_left vs bisect_right
# section: 08-binary-search
# tags: bisect_right, duplicates, count
# gotcha: On duplicates left stops before them and right stops after them. Their difference is the count.
# why: find first and last position, count of x in sorted array
from bisect import bisect_left, bisect_right
nums = [1, 3, 3, 5]
lo, hi = bisect_left(nums, 3), bisect_right(nums, 3)
print(lo, hi)
print(hi - lo)
# expect:
# 1 3
# 2
