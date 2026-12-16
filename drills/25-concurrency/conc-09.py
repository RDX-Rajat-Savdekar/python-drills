# id: conc-09
# title: queue.Queue basics
# section: 25-concurrency
# tags: queue, Queue, put, get, FIFO
# gotcha: Queue is a thread-safe FIFO; get() blocks when empty, get_nowait() raises queue.Empty.
# why: task queues, BFS-like worker pipelines
import queue

q = queue.Queue()
q.put("a")
q.put("b")
print(q.get(), q.qsize())
q.get()
try:
    q.get_nowait()
except queue.Empty:
    print("Empty")
# expect:
# a 1
# Empty
