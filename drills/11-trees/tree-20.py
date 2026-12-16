# id: tree-20
# title: Build a tree from level-order list
# section: 11-trees
# tags: build, level order, deque, None
# gotcha: Consume the list with an iterator. Each popped node takes the next two values as children.
# why: test setup, serialize and deserialize binary tree, construct tree from traversals
from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right

vals = iter([1, 2, 3, None, 4])
root = TreeNode(next(vals))
q = deque([root])
while q:
    n = q.popleft()
    l, r = next(vals, None), next(vals, None)
    if l is not None:
        n.left = TreeNode(l)
        q.append(n.left)
    if r is not None:
        n.right = TreeNode(r)
        q.append(n.right)
print(root.left.val, root.left.left, root.left.right.val, root.right.val)
# expect:
# 2 None 4 3
