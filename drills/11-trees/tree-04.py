# id: tree-04
# title: Preorder: visit, left, right
# section: 11-trees
# tags: DFS, preorder, recursion
# gotcha: Preorder records the node BEFORE recursing into its children.
# why: serialize and deserialize binary tree, construct tree from preorder and inorder
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right

root = TreeNode(2, TreeNode(1), TreeNode(3))
out = []
def pre(node):
    if node:
        out.append(node.val)
        pre(node.left)
        pre(node.right)
pre(root)
print(out)
# expect:
# [2, 1, 3]
