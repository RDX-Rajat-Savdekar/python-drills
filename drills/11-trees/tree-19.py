# id: tree-19
# title: Compare two trees together
# section: 11-trees
# tags: recursion, same tree, and
# gotcha: Handle both-None, one-None, then differing values, in that order, before recursing.
# why: same tree, subtree of another tree, symmetric tree
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def same(a, b):
    if not a and not b:
        return True
    if not a or not b or a.val != b.val:
        return False
    return same(a.left, b.left) and same(a.right, b.right)

print(same(TreeNode(1, TreeNode(2)), TreeNode(1, TreeNode(2))), same(TreeNode(1, TreeNode(2)), TreeNode(1, None, TreeNode(2))))
# expect:
# True False
