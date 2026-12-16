# id: hash-02
# title: [] raises KeyError, get does not
# section: 04-hashing
# tags: dict, get, KeyError
# gotcha: d[k] raises KeyError for a missing key; d.get(k) returns None, or the default you pass.
# why: two sum, contains duplicate, word pattern
d = {"a": 1}
print(d["a"], d.get("a"), d.get("z"), d.get("z", 0))
try:
    d["z"]
except KeyError as e:
    print("KeyError", e)
print(d)
# expect:
# 1 1 None 0
# KeyError 'z'
# {'a': 1}
