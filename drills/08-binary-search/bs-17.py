# id: bs-17
# title: Skeleton: first True
# section: 08-binary-search
# tags: predicate, first true, template
# gotcha: Search for the first index where the condition becomes true. Keep hi = mid, never mid - 1.
# why: first bad version, find peak element, find minimum in rotated array
n, bad = 8, 5
lo, hi = 1, n
while lo < hi:
    mid = (lo + hi) // 2
    if mid >= bad: hi = mid
    else: lo = mid + 1
print(lo)
# expect:
# 5
