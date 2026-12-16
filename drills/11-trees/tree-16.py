# id: tree-16
# title: Iterative preorder with a stack
# section: 11-trees
# tags: DFS, stack, iterative
# gotcha: Push right first, then left, so left pops first. A stack reverses the order.
# why: binary tree preorder traversal, avoid recursion limits, flatten binary tree
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right

stack, out = [TreeNode(1, TreeNode(2), TreeNode(3))], []
while stack:
    n = stack.pop()
    out.append(n.val)
    for child in (n.right, n.left):
        if child:
            stack.append(child)
print(out)
# expect:
# [1, 2, 3]
