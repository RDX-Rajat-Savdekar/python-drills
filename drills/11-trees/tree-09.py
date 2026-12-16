# id: tree-09
# title: nonlocal for a running best
# section: 11-trees
# tags: nonlocal, closure, diameter
# gotcha: Assigning to best inside the inner function needs nonlocal, or it creates a new local.
# why: diameter of binary tree, binary tree maximum path sum, longest univalue path
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def diameter(root):
    best = 0
    def depth(node):
        nonlocal best
        if not node:
            return 0
        l, r = depth(node.left), depth(node.right)
        best = max(best, l + r)
        return 1 + max(l, r)
    depth(root)
    return best

print(diameter(TreeNode(1, TreeNode(2, TreeNode(3), TreeNode(4)), TreeNode(5))))
# expect:
# 3
