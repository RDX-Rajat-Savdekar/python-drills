# id: heap-01
# title: heappush and heappop
# section: 09-heap
# tags: heapq, push, pop
# gotcha: heappop always returns the smallest item, not the first or last one pushed.
# why: kth largest element, merge k sorted lists, task scheduler
import heapq

h = []
for x in [5, 2, 8]:
    heapq.heappush(h, x)
print(heapq.heappop(h))
print(heapq.heappop(h))
# expect:
# 2
# 5
