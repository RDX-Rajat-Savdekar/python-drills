# id: bs-19
# title: Search on the answer space
# section: 08-binary-search
# tags: binary search on answer, feasibility
# gotcha: Binary search the answer range itself, not a list. The feasibility check must be monotonic.
# why: koko eating bananas, capacity to ship packages, minimum days to make bouquets
piles, h = [3, 6, 7, 11], 8
lo, hi = 1, max(piles)
while lo < hi:
    mid = (lo + hi) // 2
    hours = sum(-(-p // mid) for p in piles)
    if hours <= h: hi = mid
    else: lo = mid + 1
print(lo)
# expect:
# 4
