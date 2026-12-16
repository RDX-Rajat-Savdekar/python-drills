# id: intv-18
# title: Meeting rooms with end-time heap
# section: 14-intervals-sorting
# tags: heapq, meeting rooms II, end times
# gotcha: Keep a min-heap of end times. If the earliest end is <= the new start, reuse that room.
# why: meeting rooms II, car pooling
import heapq
meetings = sorted([[0, 30], [5, 10], [15, 20]])
ends = []
for s, e in meetings:
    if ends and ends[0] <= s:
        heapq.heappop(ends)
    heapq.heappush(ends, e)
print(len(ends))
# expect:
# 2
