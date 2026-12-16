# id: intv-06
# title: Sorting is stable
# section: 14-intervals-sorting
# tags: stable sort, multi-pass, ties
# gotcha: Equal keys keep their original order. Sort by the minor key first, then the major key.
# why: sort characters by frequency, custom sort order
rows = [("b", 2), ("a", 2), ("c", 1)]
rows.sort(key=lambda r: r[0])
rows.sort(key=lambda r: r[1])
print(rows)
# expect:
# [('c', 1), ('a', 2), ('b', 2)]
