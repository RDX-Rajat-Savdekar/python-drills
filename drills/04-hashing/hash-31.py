# id: hash-31
# title: Lists cannot be dict keys
# section: 04-hashing
# tags: dict, hashable, list, TypeError
# gotcha: Mutable types (list, dict, set) are unhashable: using one as a key or set item raises TypeError.
# why: group anagrams, number of distinct islands, 4sum
d = {}
try:
    d[[1, 2]] = "x"
except TypeError:
    print("TypeError")
try:
    {[1]}
except TypeError:
    print("TypeError")
print(hash((1, 2)) == hash((1, 2)))
# expect:
# TypeError
# TypeError
# True
