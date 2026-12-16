# id: cls-04
# title: Instance attributes belong to one object
# section: 19-classes
# tags: instance attribute, self
# gotcha: Attributes set on self belong to that object only. Two objects never share them.
# why: ListNode.next, TreeNode.left/right, one cache per LRUCache
class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

a = Node(1)
b = Node(2)
a.next = b
print(a.val, a.next.val, b.next)
# expect:
# 1 2 None
