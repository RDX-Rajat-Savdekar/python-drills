# id: list-14
# title: Alias vs copy
# section: 03-lists
# tags: list, alias, copy, is
# gotcha: b = a makes both names point to ONE list; use a[:], a.copy() or list(a) for a copy.
# why: subsets, permutations, combination sum, path tracking in backtracking
a = [1, 2]
b = a
c = a.copy()
d = a[:]
a.append(3)
print(b, c, d)
print(a is b, a is c, a == c)
# expect:
# [1, 2, 3] [1, 2] [1, 2]
# True False False
