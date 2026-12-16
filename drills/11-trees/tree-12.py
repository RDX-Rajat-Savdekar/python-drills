# id: tree-12
# title: Root-to-leaf paths with backtracking
# section: 11-trees
# tags: path, append, pop, backtracking
# gotcha: Append a copy (path[:]) to results, because the same path list keeps changing as you pop.
# why: binary tree paths, path sum II, sum root to leaf numbers
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right

res, path = [], []
def walk(n):
    if not n:
        return
    path.append(n.val)
    if not n.left and not n.right:
        res.append(path[:])
    walk(n.left)
    walk(n.right)
    path.pop()
walk(TreeNode(1, TreeNode(2), TreeNode(3)))
print(res)
# expect:
# [[1, 2], [1, 3]]
