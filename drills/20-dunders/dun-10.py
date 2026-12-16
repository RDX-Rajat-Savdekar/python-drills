# id: dun-10
# title: __lt__ makes heapq work
# section: 20-dunders
# tags: __lt__, heapq, priority
# gotcha: heapq compares items with <. Objects need __lt__, or push (priority, counter, obj) tuples.
# why: task scheduler, merge k lists with ListNode, Dijkstra with objects
import heapq

class N:
    def __init__(self, v):
        self.v = v
    def __lt__(self, o):
        return self.v < o.v

h = []
for v in [5, 2, 8]:
    heapq.heappush(h, N(v))
print(heapq.heappop(h).v, heapq.heappop(h).v)
# expect:
# 2 5
