# id: queue-05
# title: popleft on an empty deque
# section: 07-queue
# tags: IndexError, empty check
# gotcha: popleft() on an empty deque raises IndexError. Guard with if q or while q.
# why: BFS, number of islands, design hit counter
from collections import deque
q = deque()
try:
    q.popleft()
except IndexError as e:
    print("IndexError", e)
# expect:
# IndexError pop from an empty deque
