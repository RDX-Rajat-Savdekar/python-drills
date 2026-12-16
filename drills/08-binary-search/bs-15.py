# id: bs-15
# title: Index minus one can wrap
# section: 08-binary-search
# tags: bisect_right, negative index
# gotcha: bisect_right(x) - 1 is the last item <= x, but -1 means "none" and silently reads the last item.
# why: time based key-value store, snapshot array, find right interval
from bisect import bisect_right
times = [1, 4, 7]
for t in (5, 0):
    i = bisect_right(times, t) - 1
    print(t, i, times[i])
# expect:
# 5 1 4
# 0 -1 7
