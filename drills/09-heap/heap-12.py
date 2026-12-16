# id: heap-12
# title: nlargest and nsmallest with key
# section: 09-heap
# tags: heapq, nlargest, nsmallest, key
# gotcha: nlargest and nsmallest take a key function and return a new list, already sorted.
# why: top k frequent elements, k closest points to origin
import heapq

pts = [(3, 3), (1, 0), (2, 2)]
print(heapq.nsmallest(2, pts, key=lambda p: p[0] ** 2 + p[1] ** 2))
print(heapq.nlargest(2, [4, 9, 1, 7]))
# expect:
# [(1, 0), (2, 2)]
# [9, 7]
