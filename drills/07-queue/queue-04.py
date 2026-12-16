# id: queue-04
# title: Peek, len and truthiness
# section: 07-queue
# tags: deque, index, while q
# gotcha: q[0] peeks at the front and q[-1] at the back. An empty deque is falsy, so while q works.
# why: BFS, sliding window maximum, design circular queue
from collections import deque
q = deque([5, 6, 7])
print(q[0], q[-1], len(q))
q.clear()
print(bool(q), len(q))
# expect:
# 5 7 3
# False 0
