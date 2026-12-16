# id: ll-03
# title: Walk and print a list
# section: 10-linked-list
# tags: traversal, while cur
# gotcha: Loop with while cur, and always advance cur = cur.next or the loop never ends.
# why: reverse linked list, merge two sorted lists, palindrome linked list
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

head = ListNode(1, ListNode(2, ListNode(3)))
cur, vals = head, []
while cur:
    vals.append(cur.val)
    cur = cur.next
print("->".join(map(str, vals)))
# expect:
# 1->2->3
