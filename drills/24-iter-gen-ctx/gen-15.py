# id: gen-15
# title: Iterable class with a generator __iter__
# section: 24-iter-gen-ctx
# tags: __iter__, yield, iterable
# gotcha: Define __iter__ with yield and the class is re-iterable: each for loop gets a fresh generator.
# why: Library.__iter__, LinkedList.__iter__, Deck
class Bag:
    def __init__(self, items):
        self.items = items

    def __iter__(self):
        for x in self.items:
            yield x

b = Bag([1, 2])
print(list(b), list(b))
print(sum(b), 2 in b)
# expect:
# [1, 2] [1, 2]
# 3 True
