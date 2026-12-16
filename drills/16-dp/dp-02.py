# id: dp-02
# title: lru_cache(None) decorator
# section: 16-dp
# tags: functools, lru_cache, memoization
# gotcha: lru_cache() with no argument keeps only 128 results; pass None (or use cache) for unlimited.
# why: Climbing Stairs, Unique Paths, Coin Change
from functools import lru_cache

@lru_cache(None)
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)

print(fib(50))
# expect:
# 12586269025
