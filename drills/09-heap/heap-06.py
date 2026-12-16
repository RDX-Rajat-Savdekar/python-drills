# id: heap-06
# title: Pop everything gives sorted order
# section: 09-heap
# tags: heapq, heap sort
# gotcha: Sorted output needs repeated heappop, which costs O(log n) each. Reading the list is not enough.
# why: sort an array, merge k sorted lists
import heapq

h = [5, 3, 8, 1, 9, 2]
heapq.heapify(h)
out = [heapq.heappop(h) for _ in range(len(h))]
print(out)
print(h)
# expect:
# [1, 2, 3, 5, 8, 9]
# []
