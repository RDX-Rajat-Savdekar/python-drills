# id: tp-06
# title: Swap both ends in place
# section: 05-two-pointers
# tags: two pointers, swap, reverse
# gotcha: Tuple assignment swaps without a temp variable. Both sides are evaluated before assigning.
# why: reverse string, reverse words, rotate array
nums = [1, 2, 3, 4, 5]
l, r = 0, len(nums) - 1
while l < r:
    nums[l], nums[r] = nums[r], nums[l]
    l += 1
    r -= 1
print(nums)
# expect:
# [5, 4, 3, 2, 1]
