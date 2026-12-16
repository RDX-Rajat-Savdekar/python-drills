# id: hash-18
# title: Counter basics
# section: 04-hashing
# tags: Counter, count, collections
# gotcha: Counter(iterable) counts items; it is a dict subclass, so keys, items and len all work.
# why: valid anagram, top k frequent elements, ransom note
from collections import Counter
c = Counter("banana")
print(c)
print(c["a"], len(c), sum(c.values()))
print(Counter([1, 1, 2]), Counter())
# expect:
# Counter({'a': 3, 'n': 2, 'b': 1})
# 3 3 6
# Counter({1: 2, 2: 1}) Counter()
