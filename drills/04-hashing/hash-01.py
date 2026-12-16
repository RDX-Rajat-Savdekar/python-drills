# id: hash-01
# title: Create a dict
# section: 04-hashing
# tags: dict, literal, dict()
# gotcha: Dict keys must be unique and hashable; a repeated key in a literal silently keeps the last value.
# why: two sum, valid anagram, group anagrams
a = {"x": 1, "y": 2}
b = dict(x=1, y=2)
c = dict([("x", 1), ("y", 2)])
print(a == b == c, len(a))
print({"k": 1, "k": 2})
print({}, type({}).__name__, type(set()).__name__)
# expect:
# True 2
# {'k': 2}
# {} dict set
