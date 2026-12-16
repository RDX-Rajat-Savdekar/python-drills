# id: queue-11
# title: BFS level by level
# section: 07-queue
# tags: BFS, levels, range(len(q))
# gotcha: Freeze the level size with range(len(q)) before popping. The loop range is evaluated once.
# why: binary tree level order traversal, right side view, rotting oranges
from collections import deque
children = {1: [2, 3], 2: [4, 5], 3: [], 4: [], 5: []}
q, levels = deque([1]), []
while q:
    level = []
    for _ in range(len(q)):
        node = q.popleft()
        level.append(node)
        q.extend(children[node])
    levels.append(level)
print(levels)
# expect:
# [[1], [2, 3], [4, 5]]
