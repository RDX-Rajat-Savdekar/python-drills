# id: conc-10
# title: Producer and consumer
# section: 25-concurrency
# tags: queue, producer, consumer, sentinel
# gotcha: Send a sentinel (None) to tell the consumer to stop; otherwise it blocks forever on get().
# why: bounded buffer, logging worker, job dispatcher
# runs: local
import queue, threading

q = queue.Queue()
out = []

def consumer():
    while (item := q.get()) is not None:
        out.append(item * 10)

t = threading.Thread(target=consumer)
t.start()
for i in range(3):
    q.put(i)
q.put(None)
t.join()
print(out)
# expect:
# [0, 10, 20]
