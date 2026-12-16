# id: ll-16
# title: Copy with a node-to-node dict
# section: 10-linked-list
# tags: dict, hashing, copy
# gotcha: Nodes are hashable by identity, so a dict maps each old node to its new copy.
# why: copy list with random pointer, clone graph
class Node:
    def __init__(self, val):
        self.val, self.next, self.random = val, None, None

a, b = Node(1), Node(2)
a.next, a.random, b.random = b, b, a
old_to_new = {n: Node(n.val) for n in (a, b)}
for n in (a, b):
    old_to_new[n].next = old_to_new.get(n.next)
    old_to_new[n].random = old_to_new[n.random]
copy = old_to_new[a]
print(copy.val, copy.next.val, copy.random is copy.next, copy is a)
# expect:
# 1 2 True False
