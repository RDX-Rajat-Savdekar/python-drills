# id: conc-11
# title: task_done and join
# section: 25-concurrency
# tags: queue, task_done, join
# gotcha: q.join() blocks until every item has been matched by task_done(); count calls carefully.
# why: worker pools, 'wait for all jobs'
# runs: local
import queue, threading

q = queue.Queue()
done = []

def worker():
    while True:
        x = q.get()
        done.append(x)
        q.task_done()

threading.Thread(target=worker, daemon=True).start()
for i in range(3):
    q.put(i)
q.join()
print(done)
# expect:
# [0, 1, 2]
