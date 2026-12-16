# id: intv-07
# title: Descending string key with two passes
# section: 14-intervals-sorting
# tags: stable sort, descending string, multi-pass
# gotcha: To get one string key descending and another ascending, sort twice. Stability makes pass two safe.
# why: top k frequent words, reorder data
rows = [("ann", 2), ("bob", 2), ("cy", 5)]
rows.sort(key=lambda r: r[0], reverse=True)
rows.sort(key=lambda r: r[1])
print(rows)
# expect:
# [('bob', 2), ('ann', 2), ('cy', 5)]
