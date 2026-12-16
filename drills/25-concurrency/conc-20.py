# id: conc-20
# title: Condition wait/notify
# section: 25-concurrency
# tags: threading, Condition, wait, notify
# gotcha: wait() must be called holding the condition and re-check the predicate in a while loop.
# why: bounded buffer, blocking queue implementation
# runs: local
import threading

cond = threading.Condition()
items = []

def consumer():
    with cond:
        while not items:
            cond.wait()
        print("got", items.pop())

t = threading.Thread(target=consumer)
t.start()
with cond:
    items.append("job")
    cond.notify()
t.join()
# expect:
# got job
