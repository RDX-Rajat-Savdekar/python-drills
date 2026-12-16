# id: queue-17
# title: Monotonic deque: sliding max
# section: 07-queue
# tags: monotonic deque, window
# gotcha: Keep indices with decreasing values. Pop smaller ones from the back, expire the front by index.
# why: sliding window maximum, shortest subarray with sum at least k
from collections import deque
nums, k = [1, 3, -1, -3, 5, 3, 6, 7], 3
q, out = deque(), []
for i, x in enumerate(nums):
    while q and nums[q[-1]] <= x: q.pop()
    q.append(i)
    if q[0] <= i - k: q.popleft()
    if i >= k - 1: out.append(nums[q[0]])
print(out)
# expect:
# [3, 3, 5, 5, 6, 7]
