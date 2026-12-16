# id: hash-19
# title: Counter returns 0 for missing keys
# section: 04-hashing
# tags: Counter, missing, zero
# gotcha: Counter returns 0 for a missing key and does NOT insert it, unlike defaultdict.
# why: ransom note, permutation in string, minimum window substring
from collections import Counter
c = Counter("aab")
print(c["z"], len(c))
c["z"] += 1
print(c["z"], len(c))
print("q" in c)
# expect:
# 0 2
# 1 3
# False
