# id: dun-20
# title: __iter__ and __next__ together
# section: 20-dunders
# tags: __iter__, __next__, StopIteration
# gotcha: An iterator returns self from __iter__ and raises StopIteration from __next__. It is used up after one pass.
# why: custom iterators, understanding for loops, BSTIterator
class Count:
    def __init__(self, n):
        self.i, self.n = 0, n
    def __iter__(self):
        return self
    def __next__(self):
        if self.i >= self.n:
            raise StopIteration
        self.i += 1
        return self.i

c = Count(3)
print(list(c), list(c))
# expect:
# [1, 2, 3] []
