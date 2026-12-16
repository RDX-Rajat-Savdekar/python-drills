# id: bs-03
# title: lo < hi with hi=len-1 trap
# section: 08-binary-search
# tags: binary search, off-by-one
# gotcha: Pair lo < hi with hi = len(nums), or the last single candidate is never checked.
# why: binary search, search insert position
nums, target = [5], 5
lo, hi = 0, len(nums) - 1
while lo < hi:
    mid = (lo + hi) // 2
    if nums[mid] < target: lo = mid + 1
    else: hi = mid
print(lo, hi, nums[lo] == target)
print("loop ran:", lo < hi)
# expect:
# 0 0 True
# loop ran: False
