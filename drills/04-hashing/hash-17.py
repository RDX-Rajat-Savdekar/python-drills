# id: hash-17
# title: Counting with get(x, 0) + 1
# section: 04-hashing
# tags: dict, get, count
# gotcha: d[x] = d.get(x, 0) + 1 counts without importing anything; d[x] += 1 alone would KeyError.
# why: valid anagram, first unique character, majority element
d = {}
for x in "banana":
    d[x] = d.get(x, 0) + 1
print(d)
try:
    e = {}
    e["a"] += 1
except KeyError as err:
    print("KeyError", err)
# expect:
# {'b': 1, 'a': 3, 'n': 2}
# KeyError 'a'
