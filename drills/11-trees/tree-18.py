# id: tree-18
# title: Invert a tree with tuple swap
# section: 11-trees
# tags: recursion, swap, invert
# gotcha: Swap the children with one tuple assignment. Recurse on both sides, not just one.
# why: invert binary tree, symmetric tree, flip equivalent binary trees
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def invert(n):
    if n:
        n.left, n.right = invert(n.right), invert(n.left)
    return n

r = invert(TreeNode(1, TreeNode(2), TreeNode(3)))
print(r.left.val, r.right.val)
# expect:
# 3 2
