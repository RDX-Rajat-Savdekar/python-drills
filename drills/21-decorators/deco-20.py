# id: deco-20
# title: @lru_cache is a decorator
# section: 21-decorators
# tags: lru_cache, memoization
# gotcha: @lru_cache(maxsize=None) memoizes by arguments, so arguments must be hashable. A list argument fails.
# why: climbing stairs, house robber, memoized DFS (see 16-dp)
from functools import lru_cache

@lru_cache(maxsize=None)
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)

print(fib(50))
print(fib.cache_info().hits > 0)
try:
    fib([1])
except TypeError as e:
    print("TypeError", e)
# expect:
# 12586269025
# True
# TypeError unhashable type: 'list'
