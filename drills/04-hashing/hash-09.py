# id: hash-09
# title: keys, values and items
# section: 04-hashing
# tags: dict, keys, values, items, view
# gotcha: keys(), values() and items() return live views, not lists; wrap with list() to index or snapshot.
# why: top k frequent elements, group anagrams, sort characters by frequency
d = {"a": 1, "b": 2}
print(list(d.keys()), list(d.values()), list(d.items()))
k = d.keys()
d["c"] = 3
print(list(k))
try:
    d.keys()[0]
except TypeError as e:
    print("TypeError", e)
# expect:
# ['a', 'b'] [1, 2] [('a', 1), ('b', 2)]
# ['a', 'b', 'c']
# TypeError 'dict_keys' object is not subscriptable
