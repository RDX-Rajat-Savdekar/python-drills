# id: hash-14
# title: defaultdict(int)
# section: 04-hashing
# tags: defaultdict, int, count
# gotcha: Reading a missing key on a defaultdict INSERTS it with the default, so even d[k] lookups grow the dict.
# why: valid anagram, ransom note, subarray sum equals k
from collections import defaultdict
d = defaultdict(int)
for c in "aab":
    d[c] += 1
print(dict(d))
print(d["zzz"], len(d))
# expect:
# {'a': 2, 'b': 1}
# 0 3
