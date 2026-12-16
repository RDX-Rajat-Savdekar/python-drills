# id: tp-15
# title: Fixed window running sum
# section: 05-two-pointers
# tags: sliding window, fixed size
# gotcha: Slide by adding the entering item and subtracting the leaving one at index i - k.
# why: maximum average subarray I, sliding window maximum, permutation in string
nums = [1, 2, 3, 4, 5]
k = 3
cur = sum(nums[:k])
best = cur
for i in range(k, len(nums)):
    cur += nums[i] - nums[i - k]
    best = max(best, cur)
print(best)
# expect:
# 12
