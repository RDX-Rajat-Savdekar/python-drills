# id: hash-35
# title: Group anagrams: 26-count tuple key
# section: 04-hashing
# tags: dict, tuple, count, group anagrams
# gotcha: Turn the 26-slot count list into a tuple to use it as a dict key; lists are unhashable.
# why: group anagrams
from collections import defaultdict
groups = defaultdict(list)
for w in ["ab", "ba", "cc"]:
    count = [0] * 26
    for c in w:
        count[ord(c) - ord("a")] += 1
    groups[tuple(count)].append(w)
print(list(groups.values()))
print(len(next(iter(groups))))
# expect:
# [['ab', 'ba'], ['cc']]
# 26
