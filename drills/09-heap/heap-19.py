# id: heap-19
# title: Skeleton: k-way merge
# section: 09-heap
# tags: heapq, k-way merge, skeleton
# gotcha: Push (value, list index, position). Pop one, then push the next item from the same list.
# why: merge k sorted lists, smallest range covering k lists, kth smallest in sorted matrix
# level: extra
import heapq

lists = [[1, 4], [2, 5], [3]]
h = [(l[0], i, 0) for i, l in enumerate(lists)]
heapq.heapify(h)
out = []
while h:
    v, i, j = heapq.heappop(h)
    out.append(v)
    if j + 1 < len(lists[i]):
        heapq.heappush(h, (lists[i][j + 1], i, j + 1))
print(out)
# expect:
# [1, 2, 3, 4, 5]
