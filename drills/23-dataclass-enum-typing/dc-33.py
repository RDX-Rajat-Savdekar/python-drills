# id: dc-33
# title: NamedTuple
# section: 23-dataclass-enum-typing
# tags: typing, NamedTuple, tuple
# gotcha: NamedTuple is an immutable tuple with named fields: unpack it, index it, or use attributes.
# why: Edge(u, v, w), heap/sort entries, (row, col) pairs
from typing import NamedTuple

class Edge(NamedTuple):
    u: int
    v: int
    w: int = 1

e = Edge(0, 1)
u, v, w = e
print(e, e.w, e[1], u)
# expect:
# Edge(u=0, v=1, w=1) 1 1 0
