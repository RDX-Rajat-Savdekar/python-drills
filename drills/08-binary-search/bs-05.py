# id: bs-05
# title: Upper bound by hand
# section: 08-binary-search
# tags: upper bound, lo < hi, template
# gotcha: Change < to <= in the comparison. The answer is the first index with nums[i] > target.
# why: find first and last position, count occurrences, time based key-value store
nums, target = [1, 3, 3, 3, 5], 3
lo, hi = 0, len(nums)
while lo < hi:
    mid = (lo + hi) // 2
    if nums[mid] <= target: lo = mid + 1
    else: hi = mid
print(lo)
# expect:
# 4
