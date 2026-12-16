# id: queue-01
# title: deque as a FIFO queue
# section: 07-queue
# tags: deque, append, popleft
# gotcha: append adds at the right end, popleft removes from the left end. First in, first out.
# why: BFS, level order traversal, number of recent calls
from collections import deque
q = deque()
q.append(1)
q.append(2)
q.append(3)
print(q.popleft(), q)
# expect:
# 1 deque([2, 3])
