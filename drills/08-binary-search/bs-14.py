# id: bs-14
# title: bisect on a list of tuples
# section: 08-binary-search
# tags: bisect, tuples, sentinel
# gotcha: (3,) sorts before every (3, x) tuple. bisect_right of (3,) does NOT skip the 3s.
# why: time based key-value store, meeting rooms, merge intervals
from bisect import bisect_left, bisect_right
a = [(1, "a"), (3, "b"), (3, "c"), (5, "d")]
print(bisect_left(a, (3,)), bisect_right(a, (3,)))
print(bisect_left(a, (4,)), bisect_right(a, (3, "z")))
# expect:
# 1 1
# 3 3
