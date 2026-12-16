# id: core-20
# title: Modulo wraps around negatives
# section: 01-core
# tags: modulo, wraparound, circular
# gotcha: In Python (i - 1) % n is never negative, so circular indexing needs no special case.
# why: Rotate Array, Circular queue design, Find the Town Judge style indexing
n = 5
print((0 - 1) % n)
print((4 + 1) % n)
print((-7) % 5)
print([10, 20, 30][(0 - 1) % 3])
# expect:
# 4
# 0
# 3
# 30
