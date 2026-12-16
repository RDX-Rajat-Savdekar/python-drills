# id: hash-24
# title: Counter subtract and update
# section: 04-hashing
# tags: Counter, subtract, update
# gotcha: update ADDS counts and subtract SUBTRACTS them, allowing negatives; Counter - Counter never does.
# why: sliding window counts, minimum window substring, find all anagrams
from collections import Counter
c = Counter("aab")
c.update("ab")
print(c)
c.subtract("aaaa")
print(c)
print(+c)
print(all(v >= 0 for v in c.values()))
# expect:
# Counter({'a': 3, 'b': 2})
# Counter({'b': 2, 'a': -1})
# Counter({'b': 2})
# False
