# id: core-03
# title: + makes new, += mutates
# section: 01-core
# tags: list, +=, alias
# gotcha: On a list, a += x mutates in place, but a = a + x builds a new list.
# why: Subsets, Combination Sum, path building in backtracking
a = [1]
b = a
a = a + [2]
print(b)
a = b
a += [3]
print(b)
# expect:
# [1]
# [1, 3]
