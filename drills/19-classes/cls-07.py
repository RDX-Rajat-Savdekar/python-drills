# id: cls-07
# title: Shared mutable class attribute trap
# section: 19-classes
# tags: class attribute, mutable, trap
# gotcha: A list defined in the class body is one list shared by every instance. Create it in __init__.
# why: Graph(), Trie children, any LLD class holding a list or dict
class Bad:
    items = []
    def add(self, x):
        self.items.append(x)

a = Bad()
b = Bad()
a.add(1)
print(b.items, Bad.items)
# expect:
# [1] [1]
