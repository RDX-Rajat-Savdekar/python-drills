# id: cls-05
# title: Default arguments make nodes easy
# section: 19-classes
# tags: __init__, default args, node
# gotcha: Defaults like next=None let callers skip arguments. Keep mutable defaults out of __init__.
# why: ListNode(val=0, next=None), TreeNode(val=0, left=None, right=None)
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

n = ListNode(3, ListNode(4))
print(n.val, n.next.val, n.next.next)
# expect:
# 3 4 None
