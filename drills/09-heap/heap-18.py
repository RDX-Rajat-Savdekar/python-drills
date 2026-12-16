# id: heap-18
# title: Empty heap raises IndexError
# section: 09-heap
# tags: heapq, IndexError
# gotcha: heappop and h[0] on an empty list raise IndexError. Check the list first.
# why: loops that pop until empty, last stone weight, task scheduler
import heapq

h = []
try:
    heapq.heappop(h)
except IndexError as e:
    print("IndexError", e)
print(bool(h))
# expect:
# IndexError index out of range
# False
