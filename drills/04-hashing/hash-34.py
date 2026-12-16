# id: hash-34
# title: Group anagrams: sorted-key pattern
# section: 04-hashing
# tags: dict, defaultdict, sorted, group anagrams
# gotcha: Key by ''.join(sorted(w)): a tuple or string, never the list sorted() returns.
# why: group anagrams
from collections import defaultdict
groups = defaultdict(list)
for w in ["eat", "tea", "tan", "ate", "nat"]:
    groups["".join(sorted(w))].append(w)
print(list(groups.values()))
print(list(groups))
# expect:
# [['eat', 'tea', 'ate'], ['tan', 'nat']]
# ['aet', 'ant']
