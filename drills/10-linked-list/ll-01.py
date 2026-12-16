# id: ll-01
# title: A ListNode class
# section: 10-linked-list
# tags: ListNode, class, next
# gotcha: next is just an attribute that holds another node or None. The last node's next is None.
# why: every linked list problem
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

a = ListNode(1)
b = ListNode(2)
a.next = b
print(a.val, a.next.val, b.next)
# expect:
# 1 2 None
