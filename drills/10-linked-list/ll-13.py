# id: ll-13
# title: Remove nth from end
# section: 10-linked-list
# tags: two pointers, gap, dummy
# gotcha: Move fast n steps ahead, then move both. When fast hits the end, slow sits just before the target.
# why: remove nth node from end of list, rotate list
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

head = None
for v in [5, 4, 3, 2, 1]:
    head = ListNode(v, head)
dummy = ListNode(0, head)
slow = fast = dummy
for _ in range(2):
    fast = fast.next
while fast.next:
    slow, fast = slow.next, fast.next
slow.next = slow.next.next
cur, vals = dummy.next, []
while cur:
    vals.append(cur.val)
    cur = cur.next
print(vals)
# expect:
# [1, 2, 3, 5]
