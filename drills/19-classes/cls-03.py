# id: cls-03
# title: __init__ runs on construction
# section: 19-classes
# tags: __init__, constructor
# gotcha: Calling Class(args) creates the object, then runs __init__(self, args) on it. __init__ returns nothing.
# why: ListNode(val), TreeNode(val), Trie(), LRUCache(capacity)
class Box:
    def __init__(self, w):
        print("init", w)
        self.w = w

b = Box(5)
print(b.w)
# expect:
# init 5
# 5
