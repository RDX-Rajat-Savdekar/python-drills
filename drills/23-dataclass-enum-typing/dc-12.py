# id: dc-12
# title: order=True enables sorting
# section: 23-dataclass-enum-typing
# tags: dataclass, order, sorted
# gotcha: order=True compares instances as tuples of fields, in declared order, so sorted() and min() work.
# why: sorting Interval, Version, Job(priority, name)
from dataclasses import dataclass

@dataclass(order=True)
class Job:
    priority: int
    name: str

jobs = [Job(2, "b"), Job(1, "z"), Job(2, "a")]
print(sorted(jobs))
print(Job(1, "z") < Job(2, "a"))
# expect:
# [Job(priority=1, name='z'), Job(priority=2, name='a'), Job(priority=2, name='b')]
# True
