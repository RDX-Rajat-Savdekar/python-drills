# id: ll-04
# title: Dummy node to build forward
# section: 10-linked-list
# tags: dummy, sentinel, tail
# gotcha: Start with dummy = tail = ListNode(). Append at tail, and return dummy.next, not dummy.
# why: merge two sorted lists, add two numbers, partition list
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

dummy = tail = ListNode()
for v in [1, 2, 3]:
    tail.next = ListNode(v)
    tail = tail.next
head = dummy.next
print(head.val, dummy.val)
# expect:
# 1 0
