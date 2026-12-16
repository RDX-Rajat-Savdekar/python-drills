# id: bs-22
# title: Rotated array: find minimum
# section: 08-binary-search
# tags: rotated array, lo < hi
# gotcha: Compare nums[mid] with nums[hi], not nums[lo]. If it is bigger, the minimum is on the right.
# why: find minimum in rotated sorted array, find peak element
nums = [4, 5, 6, 1, 2, 3]
lo, hi = 0, len(nums) - 1
while lo < hi:
    mid = (lo + hi) // 2
    if nums[mid] > nums[hi]: lo = mid + 1
    else: hi = mid
print(nums[lo], lo)
# expect:
# 1 3
