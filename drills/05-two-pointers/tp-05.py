# id: tp-05
# title: Skip duplicate anchors in 3Sum
# section: 05-two-pointers
# tags: two pointers, duplicates, continue
# gotcha: Compare nums[i] with nums[i-1], not i+1. Skipping the first of a run would lose answers.
# why: 3sum, 4sum
nums = [-1, -1, 0, 1, 2]
for i in range(len(nums)):
    if i > 0 and nums[i] == nums[i - 1]:
        continue
    print(i, nums[i])
# expect:
# 0 -1
# 2 0
# 3 1
# 4 2
