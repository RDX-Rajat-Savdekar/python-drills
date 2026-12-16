# id: dp-03
# title: functools.cache shortcut
# section: 16-dp
# tags: functools, cache
# gotcha: functools.cache (3.9+) is lru_cache(maxsize=None): same thing, no parentheses.
# why: Climbing Stairs, Longest Increasing Subsequence, Word Break
from functools import cache

@cache
def ways(n):
    return 1 if n <= 1 else ways(n - 1) + ways(n - 2)

print(ways(5), ways(30))
# expect:
# 8 1346269
