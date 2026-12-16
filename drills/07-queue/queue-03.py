# id: queue-03
# title: list.pop(0) is O(n)
# section: 07-queue
# tags: list, pop(0), performance
# gotcha: list.pop(0) works but shifts every item left, so n pops cost O(n^2). Use deque.popleft().
# why: BFS, level order traversal, rotting oranges
from collections import deque
lst, dq = [1, 2, 3], deque([1, 2, 3])
print(lst.pop(0), dq.popleft())
print(lst, list(dq))
# expect:
# 1 1
# [2, 3] [2, 3]
