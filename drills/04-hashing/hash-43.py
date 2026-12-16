# id: hash-43
# title: Mutable values: shared default list
# section: 04-hashing
# tags: dict, fromkeys, alias, trap
# gotcha: dict.fromkeys(keys, []) shares ONE list across all keys; use a comprehension to give each its own.
# why: group anagrams, graph adjacency building, accounts merge
d = dict.fromkeys("ab", [])
d["a"].append(1)
print(d)
e = {k: [] for k in "ab"}
e["a"].append(1)
print(e)
print(dict.fromkeys("ab", 0))
# expect:
# {'a': [1], 'b': [1]}
# {'a': [1], 'b': []}
# {'a': 0, 'b': 0}
