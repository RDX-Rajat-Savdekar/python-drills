# id: queue-08
# title: extendleft reverses the input
# section: 07-queue
# tags: extendleft, extend
# gotcha: extendleft adds items one by one to the left, so the new items end up reversed.
# why: deque setup, design browser history, rotate list
from collections import deque
d = deque([4])
d.extend([5, 6])
d.extendleft([1, 2, 3])
print(list(d))
# expect:
# [3, 2, 1, 4, 5, 6]
