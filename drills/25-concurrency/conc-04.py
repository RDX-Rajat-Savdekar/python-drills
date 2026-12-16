# id: conc-04
# title: Lock makes the counter exact
# section: 25-concurrency
# tags: threading, Lock, with lock, counter
# gotcha: Wrap the read-modify-write in `with lock:`. The GIL does not make count += 1 atomic.
# why: thread-safe counter, bank account, rate limiter
# runs: local
import threading

count = 0
lock = threading.Lock()

def bump():
    global count
    for _ in range(1000):
        with lock:
            count += 1

ts = [threading.Thread(target=bump) for _ in range(4)]
for t in ts: t.start()
for t in ts: t.join()
print(count)
# expect:
# 4000
