# id: tp-19
# title: Window Counter equals need
# section: 05-two-pointers
# tags: sliding window, Counter equality
# gotcha: Counter == ignores keys with count 0 on Python 3.10+. Older versions wanted del at zero.
# why: permutation in string, find all anagrams in a string
from collections import Counter
s, p = "abcd", "bc"
need, k = Counter(p), len(p)
win = Counter(s[:k])
hits = [0] if win == need else []
for i in range(k, len(s)):
    win[s[i]] += 1
    win[s[i - k]] -= 1
    if win == need: hits.append(i - k + 1)
print(hits)
# expect:
# [1]
