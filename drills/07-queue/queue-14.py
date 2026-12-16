# id: queue-14
# title: Mark visited when enqueuing
# section: 07-queue
# tags: BFS, visited, enqueue
# gotcha: Add to seen at the moment you append. Each node then enters the queue at most once.
# why: number of islands, clone graph, rotting oranges
from collections import deque
graph = {1: [2, 3], 2: [4], 3: [4], 4: []}
q, seen, pushes = deque([1]), {1}, 1
while q:
    for nb in graph[q.popleft()]:
        if nb not in seen:
            seen.add(nb); q.append(nb); pushes += 1
print(pushes, sorted(seen))
# expect:
# 4 [1, 2, 3, 4]
