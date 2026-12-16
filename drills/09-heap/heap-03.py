# id: heap-03
# title: heapify works in place
# section: 09-heap
# tags: heapq, heapify
# gotcha: heapify returns None and rearranges the list in place in O(n). Don't assign its result.
# why: last stone weight, kth largest in a stream, k closest points
import heapq

nums = [5, 3, 8, 1]
result = heapq.heapify(nums)
print(result)
print(nums[0])
# expect:
# None
# 1
