# id: graph-04
# title: Reading a missing key creates it
# section: 13-graphs
# tags: defaultdict, KeyError, get
# gotcha: defaultdict inserts the key even on a plain read. Use .get(k, []) or `in` to peek.
# why: course schedule, clone graph
from collections import defaultdict
g = defaultdict(list)
g[1].append(2)
print(g[5])
print(sorted(g))
print(g.get(9, []), 9 in g)
# expect:
# []
# [1, 5]
# [] False
