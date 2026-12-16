# id: conc-15
# title: submit and future.result()
# section: 25-concurrency
# tags: ThreadPoolExecutor, submit, Future, result
# gotcha: submit returns a Future; result() waits for the value and re-raises any exception from the task.
# why: fire several jobs, collect later
# runs: local
from concurrent.futures import ThreadPoolExecutor

def risky(x):
    if x == 2:
        raise ValueError("bad 2")
    return x

with ThreadPoolExecutor(2) as pool:
    futs = [pool.submit(risky, i) for i in (1, 2)]
    print(futs[0].result())
    try:
        futs[1].result()
    except ValueError as e:
        print("ValueError", e)
# expect:
# 1
# ValueError bad 2
