# id: conc-06
# title: Lock is not re-entrant
# section: 25-concurrency
# tags: Lock, acquire, blocking=False, deadlock
# gotcha: Re-acquiring a held Lock in the same thread blocks forever. Here acquire(blocking=False) shows it's refused.
# why: method A locks and calls method B that also locks
import threading

lock = threading.Lock()
lock.acquire()
print(lock.acquire(blocking=False))
lock.release()
print(lock.acquire(blocking=False))
# expect:
# False
# True
