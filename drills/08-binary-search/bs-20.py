# id: bs-20
# title: Largest feasible: upper mid
# section: 08-binary-search
# tags: max feasible, lo = mid
# gotcha: For the LAST good value, use mid = (lo + hi + 1) // 2 with lo = mid.
# why: sqrt(x), maximize minimum distance, aggressive cows
x = 10
lo, hi = 0, x
while lo < hi:
    mid = (lo + hi + 1) // 2
    if mid * mid <= x: lo = mid
    else: hi = mid - 1
print(lo)
# expect:
# 3
