# id: hash-20
# title: most_common
# section: 04-hashing
# tags: Counter, most_common, top k
# gotcha: most_common(k) returns (item, count) pairs sorted by count desc; ties keep first-seen order.
# why: top k frequent elements, sort characters by frequency, top k frequent words
from collections import Counter
c = Counter("abbcccdd")
print(c.most_common(2))
print([x for x, _ in c.most_common(2)])
print(c.most_common()[-1])
# expect:
# [('c', 3), ('b', 2)]
# ['c', 'b']
# ('a', 1)
