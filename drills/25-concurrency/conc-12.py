# id: conc-12
# title: Bounded queue
# section: 25-concurrency
# tags: queue, maxsize, Full, put_nowait
# gotcha: Queue(maxsize=n) makes put() block when full; put_nowait raises queue.Full.
# why: bounded buffer, backpressure, rate limiting
import queue

q = queue.Queue(maxsize=2)
q.put(1)
q.put(2)
print(q.full())
try:
    q.put_nowait(3)
except queue.Full:
    print("Full")
# expect:
# True
# Full
