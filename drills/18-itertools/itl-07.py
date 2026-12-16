# id: itl-07
# title: combinations_with_replacement
# section: 18-itertools
# tags: combinations_with_replacement, reuse
# gotcha: Each element may repeat, like Combination Sum, but output is still non-decreasing by index.
# why: Combination Sum, Coin Change (brute force)
from itertools import combinations_with_replacement as cwr
print(list(cwr([1, 2], 2)))
print(len(list(cwr("abc", 2))))
# expect:
# [(1, 1), (1, 2), (2, 2)]
# 6
