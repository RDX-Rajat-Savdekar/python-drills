# id: heap-20
# title: Skeleton: two heaps for median
# section: 09-heap
# tags: heapq, median, skeleton
# gotcha: Small half is a max-heap (negated), large half a min-heap. Keep sizes equal or small half one bigger.
# why: find median from data stream, sliding window median, IPO
# level: extra
import heapq

lo, hi = [], []
for x in [5, 2, 8]:
    heapq.heappush(lo, -x)
    heapq.heappush(hi, -heapq.heappop(lo))
    if len(hi) > len(lo):
        heapq.heappush(lo, -heapq.heappop(hi))
print(-lo[0])
print(sorted(hi))
# expect:
# 5
# [8]
