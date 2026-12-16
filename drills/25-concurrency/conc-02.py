# id: conc-02
# title: Thread start and join
# section: 25-concurrency
# tags: threading, Thread, start, join
# gotcha: start() launches the thread; join() waits for it, otherwise main may finish first.
# why: LLD concurrency: running workers
# runs: local
import threading

def work():
    print("worker")

t = threading.Thread(target=work)
t.start()
t.join()
print("main done")
# expect:
# worker
# main done
