# id: tp-18
# title: Window with Counter: del at zero
# section: 05-two-pointers
# tags: sliding window, Counter, del
# gotcha: A Counter keeps keys with count 0, so len(count) never shrinks. del the key when it hits 0.
# why: longest substring with at most k distinct, fruit into baskets
from collections import Counter
s, k = "eceba", 2
count, l, best = Counter(), 0, 0
for r, ch in enumerate(s):
    count[ch] += 1
    while len(count) > k:
        count[s[l]] -= 1
        if count[s[l]] == 0: del count[s[l]]
        l += 1
    best = max(best, r - l + 1)
print(best)
# expect:
# 3
