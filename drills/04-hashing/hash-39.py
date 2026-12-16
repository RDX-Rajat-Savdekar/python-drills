# id: hash-39
# title: Sort by count, then key
# section: 04-hashing
# tags: dict, sorted, key, tuple, tie-break
# gotcha: A tuple key sorts by the first item, then the second: (-count, word) gives count desc, word asc.
# why: top k frequent words, sort characters by frequency, reorganize string
from collections import Counter
c = Counter(["b", "a", "b", "c", "a", "d"])
print(sorted(c.items(), key=lambda kv: (-kv[1], kv[0])))
print([w for w, _ in sorted(c.items(), key=lambda kv: (-kv[1], kv[0]))][:3])
# expect:
# [('a', 2), ('b', 2), ('c', 1), ('d', 1)]
# ['a', 'b', 'c']
