# id: dp-04
# title: Cached args must be hashable
# section: 16-dp
# tags: lru_cache, hashable, tuple, TypeError
# gotcha: A list argument raises TypeError: unhashable type. Convert to a tuple before calling.
# why: Partition Equal Subset Sum, Word Break, Target Sum
from functools import cache
@cache
def total(xs):
    return sum(xs)
try:
    total([1, 2, 3])
except TypeError as e:
    print("TypeError", e)
print(total((1, 2, 3)))
# expect:
# TypeError unhashable type: 'list'
# 6
