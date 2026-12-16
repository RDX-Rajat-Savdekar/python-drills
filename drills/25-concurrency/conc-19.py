# id: conc-19
# title: Semaphore limits concurrency
# section: 25-concurrency
# tags: threading, Semaphore, bounded
# gotcha: Semaphore(n) lets at most n holders in; acquire decrements and release increments the permit count.
# why: connection pool, rate limiting, parking-lot slots
import threading

sem = threading.Semaphore(2)
print(sem.acquire(blocking=False), sem.acquire(blocking=False))
print(sem.acquire(blocking=False))
sem.release()
print(sem.acquire(blocking=False))
# expect:
# True True
# False
# True
