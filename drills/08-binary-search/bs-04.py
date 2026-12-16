# id: bs-04
# title: Lower bound by hand
# section: 08-binary-search
# tags: lower bound, lo < hi, template
# gotcha: Use hi = len(nums) and hi = mid. The answer is the first index with nums[i] >= target.
# why: find first and last position, search insert position, first bad version
nums, target = [1, 3, 3, 3, 5], 3
lo, hi = 0, len(nums)
while lo < hi:
    mid = (lo + hi) // 2
    if nums[mid] < target: lo = mid + 1
    else: hi = mid
print(lo)
# expect:
# 1
