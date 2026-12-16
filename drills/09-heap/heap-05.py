# id: heap-05
# title: A heap list is not sorted
# section: 09-heap
# tags: heapq, internals
# gotcha: A heap only guarantees h[0] is smallest. The rest of the list is in no sorted order.
# why: any heap problem; never print or index a heap expecting sorted order
import heapq

h = []
for x in [5, 3, 8, 1, 9, 2]:
    heapq.heappush(h, x)
print(h)
print(sorted(h))
# expect:
# [1, 3, 2, 5, 9, 8]
# [1, 2, 3, 5, 8, 9]
