# id: queue-06
# title: maxlen keeps the last n
# section: 07-queue
# tags: maxlen, ring buffer
# gotcha: With maxlen set, appending to a full deque silently drops the item at the opposite end.
# why: moving average from data stream, design circular queue, last k items
from collections import deque
d = deque(maxlen=3)
for x in range(1, 6):
    d.append(x)
print(d)
print(list(d), d.maxlen)
# expect:
# deque([3, 4, 5], maxlen=3)
# [3, 4, 5] 3
