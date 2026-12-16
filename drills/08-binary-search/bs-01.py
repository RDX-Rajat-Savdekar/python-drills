# id: bs-01
# title: Exact search with lo <= hi
# section: 08-binary-search
# tags: binary search, template
# gotcha: With lo <= hi both ends are candidates, so move with mid + 1 and mid - 1.
# why: binary search, search a 2D matrix, find peak element
nums, target = [1, 3, 5, 7, 9], 7
lo, hi, ans = 0, len(nums) - 1, -1
while lo <= hi:
    mid = (lo + hi) // 2
    if nums[mid] == target: ans = mid; break
    elif nums[mid] < target: lo = mid + 1
    else: hi = mid - 1
print(ans)
# expect:
# 3
