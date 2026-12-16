# id: list-17
# title: in on a list is O(n)
# section: 03-lists
# tags: list, in, O(n), set
# gotcha: x in list scans every element; convert to a set first for O(1) membership.
# why: contains duplicate, intersection of two arrays, longest consecutive sequence
a = [3, 1, 2]
print(2 in a, 9 in a, 9 not in a)
s = set(a)
print(2 in s)
print([x for x in [1, 5, 2] if x in s])
# expect:
# True False True
# True
# [1, 2]
