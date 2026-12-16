# id: tree-07
# title: Return values up the recursion
# section: 11-trees
# tags: recursion, height, return
# gotcha: Combine the children's returned values with max(), then add 1 for the current node.
# why: maximum depth of binary tree, balanced binary tree, subtree of another tree
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def height(node):
    if not node:
        return 0
    return 1 + max(height(node.left), height(node.right))

print(height(TreeNode(1, TreeNode(2, TreeNode(3)), TreeNode(4))))
# expect:
# 3
