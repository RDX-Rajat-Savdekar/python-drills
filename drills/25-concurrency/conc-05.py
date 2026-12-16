# id: conc-05
# title: with lock: releases on error
# section: 25-concurrency
# tags: Lock, with, acquire, release, exception
# gotcha: `with lock:` releases the lock even if the body raises; manual acquire/release can leak it.
# why: critical sections that can throw
import threading

lock = threading.Lock()
try:
    with lock:
        raise ValueError("oops")
except ValueError:
    print("caught")
print(lock.locked())
# expect:
# caught
# False
