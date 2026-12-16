# id: queue-12
# title: No appending while iterating
# section: 07-queue
# tags: deque, RuntimeError, mutation
# gotcha: Adding to a deque inside for x in q raises RuntimeError. Use while q with popleft.
# why: BFS, level order traversal, word ladder
from collections import deque
q = deque([1, 2])
try:
    for x in q:
        q.append(x + 10)
except RuntimeError as e:
    print("RuntimeError", e)
print(list(q))
# expect:
# RuntimeError deque mutated during iteration
# [1, 2, 11]
