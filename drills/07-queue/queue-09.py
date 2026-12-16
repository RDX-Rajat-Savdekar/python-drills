# id: queue-09
# title: Deques cannot be sliced
# section: 07-queue
# tags: deque, slicing, TypeError
# gotcha: q[1:3] raises TypeError. Convert with list(q)[1:3] or use itertools.islice.
# why: design circular queue, sliding window, moving average
from collections import deque
from itertools import islice
q = deque([1, 2, 3, 4])
try:
    print(q[1:3])
except TypeError as e:
    print("TypeError", e)
print(list(q)[1:3], list(islice(q, 1, 3)))
# expect:
# TypeError sequence index must be integer, not 'slice'
# [2, 3] [2, 3]
