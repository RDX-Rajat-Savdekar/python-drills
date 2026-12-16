# id: tree-08
# title: Leaf height: 0 or 1
# section: 11-trees
# tags: height, depth, off-by-one
# gotcha: Base case 0 on None makes a leaf height 1 (counting nodes). Return -1 for edge count.
# why: maximum depth of binary tree, balanced binary tree, diameter of binary tree
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def nodes(n): return 0 if not n else 1 + max(nodes(n.left), nodes(n.right))
def edges(n): return -1 if not n else 1 + max(edges(n.left), edges(n.right))

leaf = TreeNode(5)
print(nodes(leaf), edges(leaf))
# expect:
# 1 0
