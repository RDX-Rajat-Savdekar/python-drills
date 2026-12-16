# id: ll-06
# title: None checks: cur and cur.next
# section: 10-linked-list
# tags: None, AttributeError, while
# gotcha: Check cur before cur.next in the condition, or you hit AttributeError on None.
# why: middle of the linked list, reorder list, swap nodes in pairs
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

last = ListNode(1)
print(last.next)
try:
    print(last.next.val)
except AttributeError as e:
    print("AttributeError", e)
print(bool(last and last.next))
# expect:
# None
# AttributeError 'NoneType' object has no attribute 'val'
# False
