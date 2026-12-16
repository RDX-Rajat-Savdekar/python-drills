# id: hash-05
# title: setdefault
# section: 04-hashing
# tags: dict, setdefault, grouping
# gotcha: setdefault(k, v) returns d[k], inserting v first if k is missing; it never overwrites an existing value.
# why: group anagrams, accounts merge, clone graph
d = {}
d.setdefault("a", []).append(1)
d.setdefault("a", []).append(2)
print(d)
print(d.setdefault("a", "ignored"), d.setdefault("b", 0))
print(d)
# expect:
# {'a': [1, 2]}
# [1, 2] 0
# {'a': [1, 2], 'b': 0}
