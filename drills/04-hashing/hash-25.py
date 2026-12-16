# id: hash-25
# title: Set basics
# section: 04-hashing
# tags: set, add, in, len
# gotcha: {} is an empty DICT; make an empty set with set(). Sets hold unique hashable items.
# why: contains duplicate, longest consecutive sequence, happy number
s = set()
for x in [3, 1, 3]:
    s.add(x)
print(sorted(s), len(s))
print(type({}).__name__, type({1}).__name__)
print(2 in s, 3 in s)
print(len([3, 1, 3]) != len(set([3, 1, 3])))
# expect:
# [1, 3] 2
# dict set
# False True
# True
