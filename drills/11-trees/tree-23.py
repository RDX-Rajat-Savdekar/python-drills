# id: tree-23
# title: Return a tuple for two facts
# section: 11-trees
# tags: recursion, tuple return, balanced
# gotcha: Return (height, ok) from each call, so one traversal answers both questions.
# why: balanced binary tree, diameter of binary tree, house robber III
# level: extra
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def check(n):
    if not n:
        return 0, True
    (lh, lok), (rh, rok) = check(n.left), check(n.right)
    return 1 + max(lh, rh), lok and rok and abs(lh - rh) <= 1

print(check(TreeNode(1, TreeNode(2, TreeNode(3)))))
# expect:
# (3, False)
