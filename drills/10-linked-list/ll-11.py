# id: ll-11
# title: Cycle detection
# section: 10-linked-list
# tags: fast slow, cycle, Floyd
# gotcha: A cycle means fast catches slow. No cycle means fast reaches None, so loop on fast and fast.next.
# why: linked list cycle, linked list cycle II, find the duplicate number
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

c = ListNode(3)
head = ListNode(1, ListNode(2, c))
c.next = head
slow = fast = head
while fast and fast.next:
    slow, fast = slow.next, fast.next.next
    if slow is fast:
        break
print(slow is fast)
# expect:
# True
