# id: tree-11
# title: Passing state down the tree
# section: 11-trees
# tags: recursion, parameters, depth
# gotcha: State going DOWN travels as parameters. Results going UP travel as return values.
# why: good nodes in binary tree, path sum, sum root to leaf numbers
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def good(node, mx):
    if not node:
        return 0
    mx2 = max(mx, node.val)
    return (node.val >= mx) + good(node.left, mx2) + good(node.right, mx2)

print(good(TreeNode(3, TreeNode(1, TreeNode(3)), TreeNode(4)), -float("inf")))
# expect:
# 3
