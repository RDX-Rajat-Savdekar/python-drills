# id: tp-16
# title: Variable window: shrink with while
# section: 05-two-pointers
# tags: sliding window, while shrink
# gotcha: Shrink with while, not if. One new item may force several items out, and answer is updated inside.
# why: minimum size subarray sum, longest substring without repeating
nums = [2, 3, 1, 2, 4, 3]
l = cur = 0
best = float("inf")
for r, x in enumerate(nums):
    cur += x
    while cur >= 7:
        best = min(best, r - l + 1)
        cur -= nums[l]
        l += 1
print(best)
# expect:
# 2
