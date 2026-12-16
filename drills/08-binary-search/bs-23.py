# id: bs-23
# title: Rotated array: which half is sorted
# section: 08-binary-search
# tags: rotated array, lo <= hi
# gotcha: Use nums[lo] <= nums[mid] with <=, since with two items lo == mid and the left half is sorted.
# why: search in rotated sorted array, search in rotated sorted array II
nums, target = [4, 5, 6, 7, 0, 1, 2], 0
lo, hi, ans = 0, len(nums) - 1, -1
while lo <= hi:
    mid = (lo + hi) // 2
    if nums[mid] == target: ans = mid; break
    if nums[lo] <= nums[mid]:
        if nums[lo] <= target < nums[mid]: hi = mid - 1
        else: lo = mid + 1
    elif nums[mid] < target <= nums[hi]: lo = mid + 1
    else: hi = mid - 1
print(ans)
# expect:
# 4
