# id: bs-11
# title: insort keeps a list sorted
# section: 08-binary-search
# tags: insort, sorted list
# gotcha: insort finds the spot in O(log n) but list.insert still shifts items, so one insert is O(n).
# why: contains duplicate III, count of smaller numbers after self, my calendar
from bisect import insort
nums = [1, 3, 5]
insort(nums, 4)
insort(nums, 0)
print(nums)
# expect:
# [0, 1, 3, 4, 5]
