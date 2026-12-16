# id: ll-08
# title: Multiple assignment order: right way
# section: 10-linked-list
# tags: tuple assignment, reverse, evaluation order
# gotcha: The right side is fully evaluated first. Then targets are assigned left to right.
# why: reverse linked list, reverse nodes in k-group
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

c = ListNode(3)
b = ListNode(2, c)
a = ListNode(1, b)
prev, cur = None, a
cur.next, prev, cur = prev, cur, cur.next
print(prev.val, cur.val, prev.next, cur.next.val)
# expect:
# 1 2 None 3
