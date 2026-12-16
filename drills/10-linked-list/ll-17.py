# id: ll-17
# title: Doubly linked list with sentinels
# section: 10-linked-list
# tags: prev, next, sentinel, LRU
# gotcha: Sentinel head and tail mean insert and remove never need None checks.
# why: LRU cache, LFU cache, browser history
class Node:
    def __init__(self, key=0):
        self.key, self.prev, self.next = key, None, None

head, tail = Node(), Node()
head.next, tail.prev = tail, head
n, last = Node(7), tail.prev
last.next, n.prev = n, last
n.next, tail.prev = tail, n
print(head.next.key, tail.prev.key)
n.prev.next, n.next.prev = n.next, n.prev
print(head.next is tail)
# expect:
# 7 7
# True
