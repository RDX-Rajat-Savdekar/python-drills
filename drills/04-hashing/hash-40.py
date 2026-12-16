# id: hash-40
# title: Max and min by dict value
# section: 04-hashing
# tags: dict, max, key, get
# gotcha: max(d, key=d.get) returns the KEY with the largest value; max(d) alone compares keys.
# why: majority element, top k frequent elements, most common word
d = {"a": 2, "b": 5, "c": 1}
print(max(d), max(d, key=d.get), min(d, key=d.get))
print(max(d.values()), max(d.items(), key=lambda kv: kv[1]))
# expect:
# c b c
# 5 ('b', 5)
