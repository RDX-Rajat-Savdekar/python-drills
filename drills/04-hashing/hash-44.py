# id: hash-44
# title: dict.get with a mutable default
# section: 04-hashing
# tags: dict, get, default, alias
# gotcha: d.get(k, []) returns a throwaway list that is NOT stored; appending to it changes nothing.
# why: group anagrams, graph adjacency building
d = {}
d.get("a", []).append(1)
print(d)
d.setdefault("a", []).append(1)
print(d)
d["b"] = d.get("b", []) + [2]
print(d)
# expect:
# {}
# {'a': [1]}
# {'a': [1], 'b': [2]}
