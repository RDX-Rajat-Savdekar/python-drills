# id: hash-06
# title: pop with a default
# section: 04-hashing
# tags: dict, pop, KeyError, default
# gotcha: d.pop(k) raises KeyError if k is missing; d.pop(k, default) is safe. pop returns the removed value.
# why: LRU cache, LFU cache, time based key-value store
d = {"a": 1, "b": 2}
print(d.pop("a"), d)
print(d.pop("zz", None))
try:
    d.pop("zz")
except KeyError as e:
    print("KeyError", e)
# expect:
# 1 {'b': 2}
# None
# KeyError 'zz'
