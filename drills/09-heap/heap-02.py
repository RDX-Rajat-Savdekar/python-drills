# id: heap-02
# title: Peek with h[0]
# section: 09-heap
# tags: heapq, peek
# gotcha: h[0] is the smallest item and does not remove it. h[-1] is NOT the largest.
# why: top of heap checks, sliding window maximum, find median from data stream
import heapq

h = [4, 1, 7]
heapq.heapify(h)
print(h[0])
print(len(h))
print(h[-1])
# expect:
# 1
# 3
# 7
