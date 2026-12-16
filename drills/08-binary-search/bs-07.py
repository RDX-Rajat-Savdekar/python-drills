# id: bs-07
# title: Lower mid versus upper mid
# section: 08-binary-search
# tags: infinite loop, mid rounding
# gotcha: With lo = mid you must round mid up, or lo = 0, hi = 1 loops forever.
# why: sqrt(x), koko eating bananas, split array largest sum
lo, hi = 0, 1
print((lo + hi) // 2, (lo + hi + 1) // 2)
for _ in range(2):
    mid = (lo + hi) // 2
    lo = mid
    print("lo", lo, "hi", hi)
# expect:
# 0 1
# lo 0 hi 1
# lo 0 hi 1
