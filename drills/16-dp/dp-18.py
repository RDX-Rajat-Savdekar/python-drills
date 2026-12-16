# id: dp-18
# title: Recursion depth limit
# section: 16-dp
# tags: recursion, RecursionError, bottom-up
# gotcha: Python stops near 1000 nested calls; deep top-down memo raises RecursionError, so go bottom-up.
# why: Climbing Stairs (large n), Longest Increasing Subsequence
# level: extra
from functools import cache

@cache
def f(n):
    return 0 if n == 0 else f(n - 1) + 1

try:
    f(100_000)
except RecursionError:
    print("RecursionError")
# expect:
# RecursionError
