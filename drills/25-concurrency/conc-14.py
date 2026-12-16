# id: conc-14
# title: ThreadPoolExecutor.map keeps order
# section: 25-concurrency
# tags: concurrent.futures, ThreadPoolExecutor, map
# gotcha: pool.map returns results in input order, regardless of which task finishes first.
# why: parallel downloads, batch processing
# runs: local
from concurrent.futures import ThreadPoolExecutor

def sq(x):
    return x * x

with ThreadPoolExecutor(max_workers=3) as pool:
    print(list(pool.map(sq, [1, 2, 3, 4])))
# expect:
# [1, 4, 9, 16]
