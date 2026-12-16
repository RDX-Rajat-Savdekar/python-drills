# id: dc-13
# title: Without order=True, < fails
# section: 23-dataclass-enum-typing
# tags: dataclass, order, TypeError
# gotcha: Plain @dataclass gives == but not <; sorting instances raises TypeError.
# why: heap of dataclass items, sorted(objects)
from dataclasses import dataclass

@dataclass
class Job:
    priority: int

try:
    sorted([Job(2), Job(1)])
except TypeError as e:
    print("TypeError", e)
# expect:
# TypeError '<' not supported between instances of 'Job' and 'Job'
