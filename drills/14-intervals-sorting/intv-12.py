# id: intv-12
# title: Sort dict items by value
# section: 14-intervals-sorting
# tags: dict items, sort by value, lambda
# gotcha: sorted(d) sorts keys only. Use d.items() with a key on item[1] to order by value.
# why: top k frequent elements, sort characters by frequency
d = {"a": 2, "b": 5, "c": 1}
print(sorted(d))
print(sorted(d.items(), key=lambda kv: kv[1], reverse=True))
print(sorted(d, key=d.get))
# expect:
# ['a', 'b', 'c']
# [('b', 5), ('a', 2), ('c', 1)]
# ['c', 'a', 'b']
