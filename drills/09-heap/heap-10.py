# id: heap-10
# title: Counter as tie-break fix
# section: 09-heap
# tags: heapq, tie-break, itertools.count
# gotcha: Put a unique increasing number between priority and object so comparison never reaches the object.
# why: merge k sorted lists, task scheduling with objects, event simulation
import heapq
from itertools import count

class Job:
    def __init__(self, name):
        self.name = name

tie, h = count(), []
for name in ["a", "b", "c"]:
    heapq.heappush(h, (1, next(tie), Job(name)))
print(heapq.heappop(h)[2].name)
print(heapq.heappop(h)[2].name)
# expect:
# a
# b
