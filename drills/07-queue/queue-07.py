# id: queue-07
# title: rotate moves items around
# section: 07-queue
# tags: rotate, deque
# gotcha: rotate(n) shifts right by n, so the last items wrap to the front. A negative n shifts left.
# why: rotate array, rotate list, josephus problem
from collections import deque
d = deque([1, 2, 3, 4, 5])
d.rotate(2)
print(list(d))
d.rotate(-1)
print(list(d))
# expect:
# [4, 5, 1, 2, 3]
# [5, 1, 2, 3, 4]
