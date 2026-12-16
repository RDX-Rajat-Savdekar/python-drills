# id: heap-11
# title: heappushpop vs heapreplace
# section: 09-heap
# tags: heapq, heappushpop, heapreplace
# gotcha: heappushpop pushes then pops. heapreplace pops then pushes, so it can return something smaller than the new item.
# why: kth largest in a stream, k closest points, top k frequent
import heapq

a = [2, 5, 9]
b = [2, 5, 9]
print(heapq.heappushpop(a, 1), a)
print(heapq.heapreplace(b, 1), b)
# expect:
# 1 [2, 5, 9]
# 2 [1, 5, 9]
