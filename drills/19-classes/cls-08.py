# id: cls-08
# title: Fix: build lists in __init__
# section: 19-classes
# tags: __init__, mutable, fix
# gotcha: Anything mutable that each object needs for itself must be created inside __init__ on self.
# why: Graph adjacency dict, Trie node children, Wishlist items
class Good:
    def __init__(self):
        self.items = []

a = Good()
b = Good()
a.items.append(1)
print(a.items, b.items)
# expect:
# [1] []
