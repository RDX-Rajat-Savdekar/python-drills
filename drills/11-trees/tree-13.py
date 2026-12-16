# id: tree-13
# title: Validate BST with lo and hi
# section: 11-trees
# tags: BST, bounds, float inf
# gotcha: Pass bounds down. Checking only a node against its direct children misses deeper violations.
# why: validate binary search tree, kth smallest in BST, lowest common ancestor of BST
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def valid(n, lo=-float("inf"), hi=float("inf")):
    if not n:
        return True
    return lo < n.val < hi and valid(n.left, lo, n.val) and valid(n.right, n.val, hi)

print(valid(TreeNode(5, TreeNode(1), TreeNode(7, TreeNode(4), TreeNode(8)))))
print(valid(TreeNode(2, TreeNode(1), TreeNode(3))))
# expect:
# False
# True
