# id: dc-27
# title: IntEnum compares to ints
# section: 23-dataclass-enum-typing
# tags: enum, IntEnum, Enum
# gotcha: IntEnum members are real ints: == and < work against plain numbers; plain Enum members never equal ints.
# why: log levels, priorities, sorting by severity
from enum import Enum, IntEnum

class P(IntEnum):
    LOW = 1
    HIGH = 2

class Q(Enum):
    LOW = 1

print(P.LOW == 1, P.LOW < P.HIGH, [m.name for m in sorted([P.HIGH, P.LOW])])
print(Q.LOW == 1)
# expect:
# True True ['LOW', 'HIGH']
# False
