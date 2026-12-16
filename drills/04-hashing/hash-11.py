# id: hash-11
# title: Insertion order is preserved
# section: 04-hashing
# tags: dict, order, insertion
# gotcha: Dicts remember insertion order (3.7+); overwriting a key keeps its original position.
# why: LRU cache, first unique character, group anagrams
d = {}
for k in ["b", "a", "c"]:
    d[k] = 0
d["b"] = 9
print(list(d))
del d["b"]
d["b"] = 1
print(list(d))
# expect:
# ['b', 'a', 'c']
# ['a', 'c', 'b']
