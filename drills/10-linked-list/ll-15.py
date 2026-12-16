# id: ll-15
# title: Add two numbers with carry
# section: 10-linked-list
# tags: carry, divmod, dummy
# gotcha: Use divmod(total, 10) for carry and digit. Keep looping while either list or carry remains.
# why: add two numbers, add two numbers II, plus one linked list
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

a = ListNode(9, ListNode(9))
b = ListNode(1)
dummy = tail = ListNode()
carry = 0
while a or b or carry:
    total = (a.val if a else 0) + (b.val if b else 0) + carry
    carry, digit = divmod(total, 10)
    tail.next = ListNode(digit)
    tail = tail.next
    a, b = a and a.next, b and b.next
cur, vals = dummy.next, []
while cur:
    vals.append(cur.val)
    cur = cur.next
print(vals)
# expect:
# [0, 0, 1]
