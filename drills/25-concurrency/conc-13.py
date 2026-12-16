# id: conc-13
# title: threading.Event
# section: 25-concurrency
# tags: threading, Event, set, wait
# gotcha: An Event is a flag threads can wait on: wait() blocks until another thread calls set().
# why: start signal, shutdown flag, readiness gate
# runs: local
import threading

ready = threading.Event()
log = []

def waiter():
    ready.wait()
    log.append("go")

t = threading.Thread(target=waiter)
t.start()
log.append("setup")
ready.set()
t.join()
print(log, ready.is_set())
# expect:
# ['setup', 'go'] True
