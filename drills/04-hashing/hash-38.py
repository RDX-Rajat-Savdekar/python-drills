# id: hash-38
# title: Sort dict items by value
# section: 04-hashing
# tags: dict, sorted, items, key, lambda
# gotcha: sorted(d.items(), key=...) returns a LIST of (key, value) pairs; wrap in dict() to rebuild a dict.
# why: top k frequent elements, sort characters by frequency, sort the people
d = {"a": 2, "b": 5, "c": 1}
print(sorted(d.items(), key=lambda kv: kv[1]))
print(sorted(d.items(), key=lambda kv: -kv[1])[:2])
print(sorted(d, key=d.get, reverse=True))
print(dict(sorted(d.items())))
# expect:
# [('c', 1), ('a', 2), ('b', 5)]
# [('b', 5), ('a', 2)]
# ['b', 'a', 'c']
# {'a': 2, 'b': 5, 'c': 1}
