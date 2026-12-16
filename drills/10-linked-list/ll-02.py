# id: ll-02
# title: Build a list backwards
# section: 10-linked-list
# tags: ListNode, build, reversed
# gotcha: Building from the back with head = ListNode(v, head) needs no tail pointer, but loop over reversed(values).
# why: reverse linked list, test setup for any list problem
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

head = None
for v in reversed([1, 2, 3]):
    head = ListNode(v, head)
print(head.val, head.next.val, head.next.next.val)
# expect:
# 1 2 3
