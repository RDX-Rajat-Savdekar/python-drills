# id: heap-13
# title: Top k with a size-k heap
# section: 09-heap
# tags: heapq, top-k, min-heap
# gotcha: To keep the k LARGEST, use a MIN-heap of size k and pop its smallest when it grows past k.
# why: kth largest element, top k frequent elements, kth largest in a stream
import heapq

k, h = 2, []
for x in [4, 9, 1, 7, 3]:
    heapq.heappush(h, x)
    if len(h) > k:
        heapq.heappop(h)
print(h[0])
print(sorted(h))
# expect:
# 7
# [7, 9]
