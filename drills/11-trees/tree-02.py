# id: tree-02
# title: Build a small tree by hand
# section: 11-trees
# tags: TreeNode, build
# gotcha: Build leaves first, or assign root.left and root.right afterwards. Leaves have both children None.
# why: test setup for any tree problem
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right

root = TreeNode(4)
root.left = TreeNode(2, TreeNode(1), TreeNode(3))
root.right = TreeNode(6)
print(root.left.right.val, root.right.left)
# expect:
# 3 None
