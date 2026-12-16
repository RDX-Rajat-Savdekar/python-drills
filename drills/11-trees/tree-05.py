# id: tree-05
# title: Inorder: left, visit, right
# section: 11-trees
# tags: DFS, inorder, BST
# gotcha: Inorder of a binary SEARCH tree comes out sorted. Only a BST gives that.
# why: kth smallest in BST, validate BST, binary tree inorder traversal
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right

root = TreeNode(4, TreeNode(2, TreeNode(1), TreeNode(3)), TreeNode(5))
out = []
def ino(node):
    if node:
        ino(node.left)
        out.append(node.val)
        ino(node.right)
ino(root)
print(out)
# expect:
# [1, 2, 3, 4, 5]
