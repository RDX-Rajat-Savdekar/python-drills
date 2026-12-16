# id: core-54
# title: sum with start and booleans
# section: 01-core
# tags: sum, start, bool
# gotcha: sum(lists, []) concatenates slowly, and True counts as 1, so sums can count.
# why: Flatten, Number of Good Pairs, counting with a generator
print(sum([1, 2, 3]), sum([1, 2], 10))
print(sum([[1], [2, 3]], []))
print(sum(x > 1 for x in [1, 2, 3]))
print(sum([]))
# expect:
# 6 13
# [1, 2, 3]
# 2
# 0
