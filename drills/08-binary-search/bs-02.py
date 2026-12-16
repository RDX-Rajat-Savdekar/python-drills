# id: bs-02
# title: Miss leaves lo at insert point
# section: 08-binary-search
# tags: binary search, insertion point
# gotcha: When lo <= hi fails to find the target, lo ends at where it would be inserted.
# why: search insert position, first bad version
nums, target = [1, 3, 5, 7, 9], 6
lo, hi = 0, len(nums) - 1
while lo <= hi:
    mid = (lo + hi) // 2
    if nums[mid] < target: lo = mid + 1
    else: hi = mid - 1
print(lo, hi)
# expect:
# 3 2
