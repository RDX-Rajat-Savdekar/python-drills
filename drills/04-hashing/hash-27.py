# id: hash-27
# title: Set operations
# section: 04-hashing
# tags: set, union, intersection, difference
# gotcha: a - b is difference (order matters); | union, & intersection, ^ symmetric difference.
# why: intersection of two arrays, find the difference of two arrays, missing number
a, b = {1, 2, 3}, {3, 4}
print(sorted(a | b), sorted(a & b))
print(sorted(a - b), sorted(b - a), sorted(a ^ b))
print(sorted(a.union(b)), a.issubset({1, 2, 3, 9}))
# expect:
# [1, 2, 3, 4] [3]
# [1, 2] [4] [1, 2, 4]
# [1, 2, 3, 4] True
