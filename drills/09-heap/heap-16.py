# id: heap-16
# title: Lazy deletion
# section: 09-heap
# tags: heapq, lazy deletion
# gotcha: heapq cannot remove from the middle. Mark items dead and skip them when they reach the top.
# why: sliding window maximum, task scheduler, find median in a sliding window
import heapq

h = [(1, "a"), (2, "b"), (3, "c")]
dead = {"a", "b"}
while h and h[0][1] in dead:
    heapq.heappop(h)
print(h[0])
# expect:
# (3, 'c')
