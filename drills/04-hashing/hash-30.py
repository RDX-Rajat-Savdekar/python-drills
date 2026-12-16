# id: hash-30
# title: Sets lose order and are unindexable
# section: 04-hashing
# tags: set, order, index, TypeError
# gotcha: Sets have no order and no s[0]; never print a set of strings, print sorted(s).
# why: any set-based problem, longest consecutive sequence
s = {"b", "a", "c"}
print(sorted(s))
try:
    s[0]
except TypeError as e:
    print("TypeError", e)
print(next(iter({5})), min(s), len(s))
# expect:
# ['a', 'b', 'c']
# TypeError 'set' object is not subscriptable
# 5 a 3
