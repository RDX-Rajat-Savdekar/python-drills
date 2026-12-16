# id: hash-03
# title: Assignment adds or overwrites
# section: 04-hashing
# tags: dict, assign, overwrite
# gotcha: d[k] = v inserts a new key or overwrites an existing one; there is no separate 'add'.
# why: two sum, group anagrams, LRU cache
d = {}
d["a"] = 1
d["a"] = 2
d["b"] = 3
print(d, len(d))
# expect:
# {'a': 2, 'b': 3} 2
