# id: tree-14
# title: BFS by levels with deque
# section: 11-trees
# tags: BFS, deque, levels
# gotcha: Freeze len(q) before the inner loop. That count is exactly one level.
# why: binary tree level order traversal, zigzag level order, average of levels
from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right

root = TreeNode(1, TreeNode(2, TreeNode(4)), TreeNode(3))
q, levels = deque([root]), []
while q:
    level = []
    for _ in range(len(q)):
        n = q.popleft()
        level.append(n.val)
        q.extend(c for c in (n.left, n.right) if c)
    levels.append(level)
print(levels)
# expect:
# [[1], [2, 3], [4]]
