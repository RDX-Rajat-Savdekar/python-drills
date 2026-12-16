# id: hash-10
# title: Loop over a dict
# section: 04-hashing
# tags: dict, loop, items, unpack
# gotcha: for k in d gives keys; use items() to get key and value together.
# why: top k frequent elements, subarray sum equals k, accounts merge
d = {"a": 1, "b": 2}
for k in d:
    print(k, end=" ")
print()
for k, v in d.items():
    print(k, v * 10)
print(sum(d.values()), max(d, key=d.get))
# expect:
# a b 
# a 10
# b 20
# 3 b
