# id: list-02
# title: insert and pop(0) cost O(n)
# section: 03-lists
# tags: list, insert, pop, O(n)
# gotcha: insert(0, x) and pop(0) shift every element, so they are O(n); use deque for a queue.
# why: binary tree level order, rotate array, implement queue
a = [2, 3, 4]
a.insert(0, 1)
print(a)
print(a.pop(0), a)
a.insert(99, 5)
print(a)
# expect:
# [1, 2, 3, 4]
# 1 [2, 3, 4]
# [2, 3, 4, 5]
