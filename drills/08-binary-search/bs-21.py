# id: bs-21
# title: bisect over a range with key
# section: 08-binary-search
# tags: bisect, range, answer space
# gotcha: range supports indexing, so bisect_left works on it. The key must go False to True once.
# why: koko eating bananas, capacity to ship packages
# level: extra
from bisect import bisect_left
piles, h = [3, 6, 7, 11], 8
speeds = range(1, max(piles) + 1)
i = bisect_left(speeds, True, key=lambda s: sum(-(-p // s) for p in piles) <= h)
print(speeds[i])
# expect:
# 4
