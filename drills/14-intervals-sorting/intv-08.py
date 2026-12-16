# id: intv-08
# title: reverse=True keeps tie order
# section: 14-intervals-sorting
# tags: reverse, stability, ties
# gotcha: reverse=True is NOT the same as reversing a sorted list. Equal items keep their original order.
# why: sort by frequency, top k
# level: extra
rows = [("x", 1), ("y", 1), ("z", 2)]
print(sorted(rows, key=lambda r: r[1], reverse=True))
print(sorted(rows, key=lambda r: r[1])[::-1])
# expect:
# [('z', 2), ('x', 1), ('y', 1)]
# [('z', 2), ('y', 1), ('x', 1)]
