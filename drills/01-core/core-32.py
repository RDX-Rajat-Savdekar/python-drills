# id: core-32
# title: Swap with tuple assignment
# section: 01-core
# tags: swap, tuple, unpack
# gotcha: The whole right side is evaluated first, so a, b = b, a swaps with no temp variable.
# why: Reverse String, Sort Colors, Reverse Linked List
a, b = 1, 2
a, b = b, a
print(a, b)
nums = [10, 20, 30]
nums[0], nums[2] = nums[2], nums[0]
print(nums)
# expect:
# 2 1
# [30, 20, 10]
