# id: heap-08
# title: Tie-breaks fall to the next element
# section: 09-heap
# tags: heapq, tuple, ties
# gotcha: When priorities tie, tuple comparison moves on to the next element, so that one decides the order.
# why: top k frequent words, k closest points, task scheduler
import heapq

h = [(2, "pear"), (2, "apple"), (1, "zebra")]
heapq.heapify(h)
print(heapq.heappop(h))
print(heapq.heappop(h))
print(heapq.heappop(h))
# expect:
# (1, 'zebra')
# (2, 'apple')
# (2, 'pear')
