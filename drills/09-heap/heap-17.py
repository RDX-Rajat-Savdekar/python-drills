# id: heap-17
# title: heapq.merge of sorted inputs
# section: 09-heap
# tags: heapq, merge
# gotcha: heapq.merge needs already-sorted inputs and returns a lazy iterator, so wrap it in list().
# why: merge k sorted lists, merge sorted arrays
import heapq

merged = heapq.merge([1, 4], [2, 5], [3])
print(list(merged))
# expect:
# [1, 2, 3, 4, 5]
