# id: tree-15
# title: Right side view from BFS
# section: 11-trees
# tags: BFS, levels, last element
# gotcha: The last node of each level is the one visible from the right. level[-1] picks it.
# why: binary tree right side view, find largest value in each row
from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right

root = TreeNode(1, TreeNode(2, None, TreeNode(5)), TreeNode(3))
q, view = deque([root]), []
while q:
    view.append(q[-1].val)
    q = deque(c for n in q for c in (n.left, n.right) if c)
print(view)
# expect:
# [1, 3, 5]
