# id: ll-14
# title: Merge two sorted lists
# section: 10-linked-list
# tags: merge, dummy, tail
# gotcha: Attach whichever node is smaller, then attach the leftover list with tail.next = a or b.
# why: merge two sorted lists, merge k sorted lists, sort list
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

a = ListNode(1, ListNode(4))
b = ListNode(2, ListNode(3))
dummy = tail = ListNode()
while a and b:
    if a.val <= b.val:
        tail.next, a = a, a.next
    else:
        tail.next, b = b, b.next
    tail = tail.next
tail.next = a or b
cur, vals = dummy.next, []
while cur:
    vals.append(cur.val)
    cur = cur.next
print(vals)
# expect:
# [1, 2, 3, 4]
