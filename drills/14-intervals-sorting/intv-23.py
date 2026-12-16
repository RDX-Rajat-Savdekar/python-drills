# id: intv-23
# title: itemgetter as a key
# section: 14-intervals-sorting
# tags: operator.itemgetter, key, tuple key
# gotcha: itemgetter(1) is a faster lambda x: x[1]. Several indices give a tuple key.
# why: sort by column, merge intervals
# level: extra
from operator import itemgetter
rows = [("a", 2, 9), ("b", 1, 7), ("c", 2, 3)]
print(sorted(rows, key=itemgetter(1)))
print(sorted(rows, key=itemgetter(1, 2)))
# expect:
# [('b', 1, 7), ('a', 2, 9), ('c', 2, 3)]
# [('b', 1, 7), ('c', 2, 3), ('a', 2, 9)]
