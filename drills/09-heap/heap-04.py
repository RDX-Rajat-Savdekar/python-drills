# id: heap-04
# title: Max-heap by negating
# section: 09-heap
# tags: heapq, negation, max-heap
# gotcha: heapq is a MIN-heap only. Negate on push AND on pop.
# why: kth largest, top k frequent, last stone weight
import heapq

nums = [3, 1, 4]
h = [-x for x in nums]
heapq.heapify(h)
top = -heapq.heappop(h)
print(top)
# expect:
# 4
