# id: tp-17
# title: Window with a set
# section: 05-two-pointers
# tags: sliding window, set, max
# gotcha: Remove from the left until the new character is no longer in the set, then add it.
# why: longest substring without repeating characters
s = "abcabcbb"
seen, l, best = set(), 0, 0
for r, ch in enumerate(s):
    while ch in seen:
        seen.remove(s[l])
        l += 1
    seen.add(ch)
    best = max(best, r - l + 1)
print(best)
# expect:
# 3
