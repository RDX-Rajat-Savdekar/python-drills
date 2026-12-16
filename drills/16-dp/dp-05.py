# id: dp-05
# title: cache_info and cache_clear
# section: 16-dp
# tags: lru_cache, cache_info, cache_clear
# gotcha: Cached state survives between calls (and between test cases); call cache_clear() to reset it.
# why: Any memoised solution run against several test cases
from functools import cache

@cache
def sq(n):
    return n * n

sq(2); sq(2); sq(3)
print(sq.cache_info())
sq.cache_clear()
print(sq.cache_info().currsize)
# expect:
# CacheInfo(hits=1, misses=2, maxsize=None, currsize=2)
# 0
