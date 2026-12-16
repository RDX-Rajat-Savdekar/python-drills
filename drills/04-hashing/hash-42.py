# id: hash-42
# title: Index map for a pattern check
# section: 04-hashing
# tags: dict, zip, mapping, bijection
# gotcha: Check both directions (two dicts, or compare set sizes) or one letter can map to two others.
# why: isomorphic strings, word pattern
a, b = "egg", "add"
m1, m2 = {}, {}
ok = True
for x, y in zip(a, b):
    if m1.setdefault(x, y) != y or m2.setdefault(y, x) != x:
        ok = False
print(ok, m1)
print(len(set(a)) == len(set(b)) == len(set(zip(a, b))))
# expect:
# True {'e': 'a', 'g': 'd'}
# True
