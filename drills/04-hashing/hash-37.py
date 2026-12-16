# id: hash-37
# title: First unique character
# section: 04-hashing
# tags: dict, Counter, first unique, order
# gotcha: Count first, then scan the ORIGINAL string in order; the dict alone does not know first position wins.
# why: first unique character in a string, first non-repeating, unique morse code
from collections import Counter
s = "leetcode"
c = Counter(s)
for i, ch in enumerate(s):
    if c[ch] == 1:
        print(i, ch)
        break
print(next((k for k, v in c.items() if v == 1), None))
# expect:
# 0 l
# l
