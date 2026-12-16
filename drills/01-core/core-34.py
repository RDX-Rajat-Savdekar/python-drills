# id: core-34
# title: Swap order trap with nodes
# section: 01-core
# tags: swap, evaluation-order, linked-list
# gotcha: In 'cur, cur.next = x, y', cur is rebound first, so cur.next hits the NEW cur.
# why: Reverse Linked List, Swap Nodes in Pairs, Reverse Nodes in k-Group
from types import SimpleNamespace as N
n1, n2 = N(next=None), N(next=None)
cur = n1
cur, cur.next = n2, "X"
print(n1.next, n2.next)
cur = n1
cur.next, cur = "Y", n2
print(n1.next, n2.next)
# expect:
# None X
# Y X
