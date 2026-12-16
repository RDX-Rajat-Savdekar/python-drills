# id: dc-01
# title: Dataclass writes the boilerplate
# section: 23-dataclass-enum-typing
# tags: dataclass, __init__, __repr__, __eq__
# gotcha: @dataclass generates __init__, __repr__ and __eq__ from the annotated fields, in order.
# why: LLD models: Point, Order, Task, Edge
from dataclasses import dataclass

@dataclass
class Point:
    x: int
    y: int

p = Point(1, 2)
print(p)
print(p == Point(1, 2), p is Point(1, 2))
# expect:
# Point(x=1, y=2)
# True False
