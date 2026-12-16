# id: tree-22
# title: Serialize a tree to a list
# section: 11-trees
# tags: serialize, preorder, None marker
# gotcha: Write a None marker for every missing child. Without markers the shape cannot be rebuilt.
# why: serialize and deserialize binary tree, subtree of another tree
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def ser(n):
    return [None] if not n else [n.val] + ser(n.left) + ser(n.right)

print(ser(TreeNode(1, TreeNode(2), TreeNode(3, None, TreeNode(4)))))
# expect:
# [1, 2, None, None, 3, None, 4, None, None]
