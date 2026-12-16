# id: queue-02
# title: Both ends of a deque
# section: 07-queue
# tags: deque, appendleft, pop
# gotcha: appendleft and popleft work on the left end, append and pop on the right. All four are O(1).
# why: sliding window maximum, palindrome, 0-1 BFS
from collections import deque
q = deque([2, 3])
q.appendleft(1)
q.append(4)
print(q)
print(q.pop(), q.popleft(), q)
# expect:
# deque([1, 2, 3, 4])
# 4 1 deque([2, 3])
