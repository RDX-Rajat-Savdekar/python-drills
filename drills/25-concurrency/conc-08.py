# id: conc-08
# title: Class with a lock per instance
# section: 25-concurrency
# tags: Lock, self._lock, thread-safe class
# gotcha: Create the lock in __init__ (one per object) and guard every method that touches shared state.
# why: thread-safe Counter, BankAccount, Cache
# runs: local
import threading

class Counter:
    def __init__(self):
        self._n = 0
        self._lock = threading.Lock()

    def inc(self):
        with self._lock:
            self._n += 1

c = Counter()
ts = [threading.Thread(target=lambda: [c.inc() for _ in range(500)]) for _ in range(3)]
for t in ts: t.start()
for t in ts: t.join()
print(c._n)
# expect:
# 1500
