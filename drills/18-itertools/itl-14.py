# id: itl-14
# title: count and cycle, bounded
# section: 18-itertools
# tags: count, cycle, infinite
# gotcha: count() and cycle() never end; bound them with zip, islice or a break.
# why: Rotating Round Robin, Generating ids, Task Scheduler
# level: extra
from itertools import count, cycle, islice
print(list(zip("abc", count(1))))
print(list(islice(cycle("xy"), 5)))
# expect:
# [('a', 1), ('b', 2), ('c', 3)]
# ['x', 'y', 'x', 'y', 'x']
