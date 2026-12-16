# id: dc-36
# title: collections.namedtuple
# section: 23-dataclass-enum-typing
# tags: namedtuple, collections
# gotcha: namedtuple('P', 'x y') is the older untyped form; same behaviour as NamedTuple, no annotations.
# why: older code, quick (r, c) records
from collections import namedtuple

P = namedtuple("P", ["x", "y"])
p = P(1, 2)
print(p, p.x + p.y, P._fields)
# expect:
# P(x=1, y=2) 3 ('x', 'y')
