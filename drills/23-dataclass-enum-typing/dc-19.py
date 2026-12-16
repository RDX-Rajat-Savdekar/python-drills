# id: dc-19
# title: Enum basics: name and value
# section: 23-dataclass-enum-typing
# tags: enum, name, value
# gotcha: Each member is a singleton with .name (string) and .value (whatever you assigned).
# why: OrderStatus, Direction, VehicleType, ElevatorState
from enum import Enum

class Color(Enum):
    RED = 1
    GREEN = 2

c = Color.RED
print(c, c.name, c.value)
print(repr(c))
# expect:
# Color.RED RED 1
# <Color.RED: 1>
