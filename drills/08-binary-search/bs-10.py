# id: bs-10
# title: Membership check after bisect
# section: 08-binary-search
# tags: bisect, bounds check
# gotcha: bisect_left can return len(nums). Check i < len(nums) before reading nums[i].
# why: search in sorted array, contains duplicate III
from bisect import bisect_left
nums = [1, 3, 5]
for x in (3, 4, 6):
    i = bisect_left(nums, x)
    print(x, i, i < len(nums) and nums[i] == x)
# expect:
# 3 1 True
# 4 2 False
# 6 3 False
