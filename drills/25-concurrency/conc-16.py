# id: conc-16
# title: Threads share memory
# section: 25-concurrency
# tags: threading, shared state, list append
# gotcha: Threads see the same objects; list.append from several threads is safe, but += on a number is not.
# why: choosing threading vs multiprocessing
# runs: local
import threading

shared = []
def add(x):
    shared.append(x)

ts = [threading.Thread(target=add, args=(i,)) for i in range(3)]
for t in ts: t.start()
for t in ts: t.join()
print(sorted(shared))
# expect:
# [0, 1, 2]
