# id: hash-33
# title: frozenset as a key
# section: 04-hashing
# tags: frozenset, hashable, key
# gotcha: frozenset is an immutable set, so it can be a dict key or live inside another set.
# why: group anagrams variants, accounts merge, unique sets of words
fs = frozenset([2, 1, 2])
print(sorted(fs), len(fs))
d = {fs: "x"}
print(d[frozenset([1, 2])])
print({frozenset({1, 2}), frozenset({2, 1})} == {frozenset({1, 2})})
try:
    fs.add(3)
except AttributeError as e:
    print("AttributeError")
# expect:
# [1, 2] 2
# x
# True
# AttributeError
