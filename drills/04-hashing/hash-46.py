# id: hash-46
# title: Counter on lists needs hashable items
# section: 04-hashing
# tags: Counter, tuple, hashable, TypeError
# gotcha: Counter counts hashable items only; convert inner lists to tuples first.
# why: group anagrams, number of distinct islands, duplicate subtrees
# level: extra
from collections import Counter
rows = [[1, 2], [1, 2], [3]]
try:
    Counter(rows)
except TypeError as e:
    print("TypeError", e)
print(Counter(tuple(r) for r in rows))
# expect:
# TypeError unhashable type: 'list'
# Counter({(1, 2): 2, (3,): 1})
