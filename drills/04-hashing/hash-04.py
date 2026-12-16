# id: hash-04
# title: in checks KEYS
# section: 04-hashing
# tags: dict, in, keys, membership
# gotcha: k in d tests keys, not values; it is O(1) on average. Use v in d.values() for values (O(n)).
# why: contains duplicate, two sum, happy number
d = {"a": 10}
print("a" in d, 10 in d, 10 in d.values())
print("z" not in d)
# expect:
# True False True
# True
