# id: hash-45
# title: Check and delete in one step
# section: 04-hashing
# tags: dict, pop, default, count
# gotcha: Decrement a count and delete the key at zero so len(d) tracks distinct items.
# why: minimum window substring, longest substring with at most k distinct, fruits into baskets
d = {"a": 2, "b": 1}
for c in "ab":
    d[c] -= 1
    if d[c] == 0:
        del d[c]
print(d, len(d))
# expect:
# {'a': 1} 1
