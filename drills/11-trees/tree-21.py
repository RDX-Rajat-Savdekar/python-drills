# id: tree-21
# title: Lowest common ancestor skeleton
# section: 11-trees
# tags: LCA, recursion, skeleton
# gotcha: If both sides return a node, the current node is the LCA. Otherwise pass up the non-None one.
# why: lowest common ancestor of a binary tree, lowest common ancestor of BST
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def lca(n, p, q):
    if not n or n.val in (p, q):
        return n
    l, r = lca(n.left, p, q), lca(n.right, p, q)
    return n if l and r else l or r

root = TreeNode(3, TreeNode(5, TreeNode(6), TreeNode(2)), TreeNode(1))
print(lca(root, 6, 2).val, lca(root, 6, 1).val)
# expect:
# 5 3
