# id: tree-03
# title: The None base case
# section: 11-trees
# tags: recursion, base case, None
# gotcha: Every tree recursion starts with if not node. Without it you call .left on None.
# why: maximum depth, same tree, invert binary tree
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def count(node):
    if not node:
        return 0
    return 1 + count(node.left) + count(node.right)

print(count(TreeNode(1, TreeNode(2), TreeNode(3))), count(None))
# expect:
# 3 0
