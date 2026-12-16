# id: hash-23
# title: Counter elements
# section: 04-hashing
# tags: Counter, elements, expand
# gotcha: elements() expands counts back into repeated items, grouped by key in insertion order.
# why: intersection of two arrays II, sort characters by frequency
from collections import Counter
c = Counter("abab")
print(list(c.elements()))
print("".join(sorted(c.elements())))
print("".join(k * v for k, v in c.most_common()))
# expect:
# ['a', 'a', 'b', 'b']
# aabb
# aabb
