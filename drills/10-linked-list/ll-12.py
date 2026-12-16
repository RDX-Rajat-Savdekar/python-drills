# id: ll-12
# title: is vs == for nodes
# section: 10-linked-list
# tags: is, ==, identity, ListNode
# gotcha: Without __eq__, == on nodes is identity. Two nodes with the same val are not equal.
# why: cycle detection, intersection of two linked lists, copy list with random pointer
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

a, b = ListNode(1), ListNode(1)
print(a == b, a is b, a.val == b.val)
c = a
print(c is a, a.next is None)
# expect:
# False False True
# True True
