# id: ll-10
# title: Fast and slow pointers: middle
# section: 10-linked-list
# tags: fast slow, middle
# gotcha: Fast moves two steps. On an even length slow stops at the second middle node.
# why: middle of the linked list, palindrome linked list, sort list
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

head = None
for v in [4, 3, 2, 1]:
    head = ListNode(v, head)
slow = fast = head
while fast and fast.next:
    slow, fast = slow.next, fast.next.next
print(slow.val)
# expect:
# 3
