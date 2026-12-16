# id: tree-06
# title: Postorder: left, right, visit
# section: 11-trees
# tags: DFS, postorder, recursion
# gotcha: Postorder visits a node AFTER both subtrees, so children are always finished first.
# why: delete tree, binary tree maximum path sum, diameter of binary tree
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right

root = TreeNode(2, TreeNode(1), TreeNode(3))
out = []
def post(node):
    if node:
        post(node.left)
        post(node.right)
        out.append(node.val)
post(root)
print(out)
# expect:
# [1, 3, 2]
