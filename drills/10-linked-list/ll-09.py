# id: ll-09
# title: Multiple assignment order: wrong way
# section: 10-linked-list
# tags: tuple assignment, reverse, trap
# gotcha: Assigning cur before cur.next makes cur.next refer to the NEW cur, so you cut the wrong link.
# why: reverse linked list; a classic bug when rewriting the loop
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

c = ListNode(3)
b = ListNode(2, c)
a = ListNode(1, b)
prev, cur = None, a
prev, cur, cur.next = cur, cur.next, prev
print(prev.val, cur.val, prev.next.val, cur.next)
# expect:
# 1 2 2 None
