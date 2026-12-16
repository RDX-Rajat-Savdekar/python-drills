# id: heap-07
# title: Tuples as priorities
# section: 09-heap
# tags: heapq, tuple
# gotcha: Tuples compare element by element, so put the priority first and the payload after it.
# why: task scheduler, k closest points to origin, reorganize string
import heapq

h = []
heapq.heappush(h, (3, "write"))
heapq.heappush(h, (1, "plan"))
heapq.heappush(h, (2, "code"))
print(heapq.heappop(h))
print(h[0])
# expect:
# (1, 'plan')
# (2, 'code')
