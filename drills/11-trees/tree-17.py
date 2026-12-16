# id: tree-17
# title: Iterative inorder with a stack
# section: 11-trees
# tags: DFS, stack, inorder, iterative
# gotcha: Go left as far as possible pushing nodes, then pop, visit, and move to the right child.
# why: kth smallest in BST, binary tree inorder traversal, BST iterator
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right

cur, stack, out = TreeNode(2, TreeNode(1), TreeNode(3)), [], []
while cur or stack:
    while cur:
        stack.append(cur)
        cur = cur.left
    cur = stack.pop()
    out.append(cur.val)
    cur = cur.right
print(out)
# expect:
# [1, 2, 3]
