# id: tp-03
# title: Sorted two-sum move rules
# section: 05-two-pointers
# tags: two pointers, if/elif/else
# gotcha: Sum too small moves l right, too big moves r left. Only one pointer moves per step.
# why: two sum II, 3sum, 4sum
nums = [1, 2, 4, 7, 11]
target = 9
l, r = 0, len(nums) - 1
while l < r:
    s = nums[l] + nums[r]
    if s < target:
        l += 1
    elif s > target:
        r -= 1
    else:
        break
print(l, r)
# expect:
# 1 3
