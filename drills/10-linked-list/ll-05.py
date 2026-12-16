# id: ll-05
# title: Why a dummy node helps
# section: 10-linked-list
# tags: dummy, sentinel, delete
# gotcha: A dummy before the head lets you delete the head with the same code as any other node.
# why: remove linked list elements, remove nth node from end, merge two sorted lists
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

head = ListNode(1, ListNode(2, ListNode(3)))
dummy = ListNode(0, head)
prev = dummy
prev.next = prev.next.next
print(dummy.next.val)
# expect:
# 2
