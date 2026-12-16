# id: cls-02
# title: self is the object
# section: 19-classes
# tags: self, method
# gotcha: obj.m() is just Class.m(obj): self is the object you called the method on.
# why: reading any LLD class, LRUCache, Trie, MinStack
class Counter:
    def __init__(self):
        self.n = 0
    def bump(self):
        self.n += 1

c = Counter()
c.bump()
Counter.bump(c)
print(c.n)
# expect:
# 2
