# id: bt-21
# title: Backtracking cost grows fast
# section: 15-backtracking
# tags: exponential, count, len(res)
# gotcha: Subsets are 2**n, permutations n!. Use len(res) to sanity-check your recursion on a tiny n.
# why: subsets, permutations
# level: extra
from itertools import permutations
n = 4
print(2 ** n, len(list(permutations(range(n)))))
# expect:
# 16 24
