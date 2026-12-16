# id: queue-15
# title: Marking at dequeue duplicates work
# section: 07-queue
# tags: BFS, visited, duplicates
# gotcha: Marking when popped lets a node be queued many times first, which is wasteful on dense graphs.
# why: number of islands, pacific atlantic water flow
from collections import deque
graph = {1: [2, 3], 2: [4], 3: [4], 4: []}
q, seen, pushes = deque([1]), set(), 1
while q:
    node = q.popleft()
    if node in seen: continue
    seen.add(node)
    for nb in graph[node]:
        q.append(nb); pushes += 1
print(pushes)
# expect:
# 5
