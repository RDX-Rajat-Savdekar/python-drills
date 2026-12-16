# id: ll-07
# title: Reverse a list iteratively
# section: 10-linked-list
# tags: reverse, prev, cur
# gotcha: Three names move together: save next, point cur back at prev, then step both forward.
# why: reverse linked list, palindrome linked list, reverse nodes in k-group
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

head = ListNode(1, ListNode(2, ListNode(3)))
prev, cur = None, head
while cur:
    cur.next, prev, cur = prev, cur, cur.next
print(prev.val, prev.next.val, prev.next.next.val)
# expect:
# 3 2 1
