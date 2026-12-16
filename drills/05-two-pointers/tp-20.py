# id: tp-20
# title: Skeleton: window, at most k bad
# section: 05-two-pointers
# tags: sliding window, skeleton
# gotcha: Expand r every step, shrink l only while invalid, then take max of r - l + 1.
# why: max consecutive ones III, longest repeating character replacement
nums, k = [1, 1, 0, 0, 1, 1, 1, 0], 2
l = zeros = best = 0
for r, x in enumerate(nums):
    if x == 0: zeros += 1
    while zeros > k:
        if nums[l] == 0: zeros -= 1
        l += 1
    best = max(best, r - l + 1)
print(best)
# expect:
# 7
