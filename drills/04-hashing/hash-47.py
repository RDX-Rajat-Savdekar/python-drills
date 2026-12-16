# id: hash-47
# title: 1, 1.0 and True collide
# section: 04-hashing
# tags: dict, hash, bool, equality
# gotcha: 1, 1.0 and True are equal and hash the same, so they collide as one dict key.
# why: contains duplicate, design hashset, mixed-type keys
# level: extra
d = {1: "a"}
d[1.0] = "b"
d[True] = "c"
print(d, len(d))
print(hash(2) == hash(2.0), {1, True, 1.0})
# expect:
# {1: 'c'} 1
# True {1}
