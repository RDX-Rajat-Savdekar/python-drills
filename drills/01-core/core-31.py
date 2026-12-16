# id: core-31
# title: Star unpacking
# section: 01-core
# tags: unpack, star, splat
# gotcha: *name soaks up the leftover items as a LIST (empty if none), and only one star is allowed.
# why: Merge Intervals, Reorder List, head/tail splitting
first, *rest = [1, 2, 3, 4]
print(first, rest)
*init, last = [1, 2, 3, 4]
print(init, last)
a, *mid, b = [1, 2]
print(a, mid, b)
# expect:
# 1 [2, 3, 4]
# [1, 2, 3] 4
# 1 [] 2
