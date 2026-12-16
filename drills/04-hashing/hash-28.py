# id: hash-28
# title: Set methods accept any iterable
# section: 04-hashing
# tags: set, union, update, list
# gotcha: Method forms like a.union(list) take any iterable, but the operators need two sets.
# why: intersection of two arrays, contains duplicate, longest consecutive sequence
# level: extra
a = {1, 2}
print(sorted(a.union([5, 6])))
try:
    a | [5, 6]
except TypeError as e:
    print("TypeError")
a.update([7, 8])
print(sorted(a))
print(sorted(a.intersection([1, 7, 99])))
# expect:
# [1, 2, 5, 6]
# TypeError
# [1, 2, 7, 8]
# [1, 7]
