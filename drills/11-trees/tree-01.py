# id: tree-01
# title: A TreeNode class
# section: 11-trees
# tags: TreeNode, class, None
# gotcha: A missing child is None, not an empty node. Always check before using .left or .right.
# why: every binary tree problem
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right

root = TreeNode(1, TreeNode(2), TreeNode(3))
print(root.val, root.left.val, root.right.val)
print(root.left.left)
# expect:
# 1 2 3
# None
