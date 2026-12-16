# id: core-09
# title: Slice copy is a new list
# section: 01-core
# tags: copy, slice, list
# gotcha: lst[:] and lst.copy() make a new outer list, so appending to one does not touch the other.
# why: Subsets, Permutations (path[:]), Combination Sum
a = [1, 2, 3]
b = a[:]
b.append(4)
print(a)
print(b)
print(a == b[:3])
# expect:
# [1, 2, 3]
# [1, 2, 3, 4]
# True
