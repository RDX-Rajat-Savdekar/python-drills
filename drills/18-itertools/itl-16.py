# id: itl-16
# title: operator.itemgetter as a key
# section: 18-itertools
# tags: operator, itemgetter, sort key
# gotcha: itemgetter(1) is the same as lambda t: t[1]; itemgetter(1, 0) returns a tuple key.
# why: Top K Frequent Elements, Merge Intervals, Sort by Frequency
from operator import itemgetter
pairs = [("a", 2), ("b", 1), ("c", 2)]
print(sorted(pairs, key=itemgetter(1)))
print(sorted(pairs, key=itemgetter(1, 0), reverse=True))
# expect:
# [('b', 1), ('a', 2), ('c', 2)]
# [('c', 2), ('a', 2), ('b', 1)]
