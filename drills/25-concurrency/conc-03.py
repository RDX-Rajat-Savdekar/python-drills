# id: conc-03
# title: Thread args and results
# section: 25-concurrency
# tags: threading, Thread, args, results list
# gotcha: Pass args=(...) as a tuple; threads can't return values, so write into a pre-sized list slot.
# why: parallel fetch/compute, one result per thread
# runs: local
import threading

res = [None] * 3

def work(i):
    res[i] = i * i

ts = [threading.Thread(target=work, args=(i,)) for i in range(3)]
for t in ts:
    t.start()
for t in ts:
    t.join()
print(res)
# expect:
# [0, 1, 4]
