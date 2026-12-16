# id: queue-13
# title: Queue of (node, depth) tuples
# section: 07-queue
# tags: BFS, tuples, distance
# gotcha: Carry the depth inside the queue item and unpack it on pop with node, d = q.popleft().
# why: shortest path in binary matrix, word ladder, open the lock
from collections import deque
graph = {1: [2, 3], 2: [4], 3: [4], 4: []}
q, seen, dist = deque([(1, 0)]), {1}, {}
while q:
    node, d = q.popleft()
    dist[node] = d
    for nb in graph[node]:
        if nb not in seen:
            seen.add(nb)
            q.append((nb, d + 1))
print(dist)
# expect:
# {1: 0, 2: 1, 3: 1, 4: 2}
