# id: hash-08
# title: update merges dicts
# section: 04-hashing
# tags: dict, update, merge, |
# gotcha: update overwrites matching keys with the right-hand values; d1 | d2 makes a merged copy (3.9+).
# why: merge accounts, design hashmap, LFU cache
a = {"x": 1, "y": 2}
a.update({"y": 20, "z": 30})
print(a)
print({"x": 1} | {"x": 9, "w": 0})
a.update(q=5)
print(a)
# expect:
# {'x': 1, 'y': 20, 'z': 30}
# {'x': 9, 'w': 0}
# {'x': 1, 'y': 20, 'z': 30, 'q': 5}
