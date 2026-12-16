# id: dun-19
# title: __iter__ makes a class iterable
# section: 20-dunders
# tags: __iter__, iteration, yield
# gotcha: __iter__ must return an iterator. Writing it with yield is the easiest way.
# why: custom collections, iterating a linked list or tree class
class LinkedBag:
    def __init__(self, items):
        self.items = items
    def __iter__(self):
        for x in self.items:
            yield x

b = LinkedBag([1, 2, 3])
print(list(b), sum(b), max(b))
print(list(b))
# expect:
# [1, 2, 3] 6 3
# [1, 2, 3]
