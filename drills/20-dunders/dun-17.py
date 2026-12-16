# id: dun-17
# title: __setitem__ and __delitem__
# section: 20-dunders
# tags: __setitem__, __delitem__, dict-like
# gotcha: obj[k] = v calls __setitem__, and del obj[k] calls __delitem__. Wrap a dict to build a dict-like class.
# why: LRUCache with cache[key], custom maps, sparse structures
class Bag:
    def __init__(self):
        self.d = {}
    def __setitem__(self, k, v):
        self.d[k] = v
    def __getitem__(self, k):
        return self.d[k]
    def __delitem__(self, k):
        del self.d[k]

b = Bag()
b["a"] = 1
print(b["a"])
del b["a"]
print(b.d)
# expect:
# 1
# {}
