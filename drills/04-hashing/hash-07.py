# id: hash-07
# title: del and popitem
# section: 04-hashing
# tags: dict, del, popitem
# gotcha: del d[k] removes a key (KeyError if absent); popitem() removes the LAST inserted pair.
# why: LRU cache, LFU cache, design hashmap
d = {"a": 1, "b": 2, "c": 3}
del d["a"]
print(d)
print(d.popitem(), d)
d.clear()
print(d)
# expect:
# {'b': 2, 'c': 3}
# ('c', 3) {'b': 2}
# {}
