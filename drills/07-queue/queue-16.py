# id: queue-16
# title: Seed the queue with many starts
# section: 07-queue
# tags: multi-source BFS, queue
# gotcha: Put every source in the queue at distance 0 first. They then spread outward in lockstep.
# why: rotting oranges, walls and gates, 01 matrix
from collections import deque
row = [2, 1, 1, 1, 2]
q = deque((i, 0) for i, v in enumerate(row) if v == 2)
seen = {i for i, _ in q}
while q:
    i, t = q.popleft()
    for j in (i - 1, i + 1):
        if 0 <= j < len(row) and j not in seen:
            seen.add(j); q.append((j, t + 1))
print(t)
# expect:
# 2
