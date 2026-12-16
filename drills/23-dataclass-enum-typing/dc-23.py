# id: dc-23
# title: Enum members are not ordered
# section: 23-dataclass-enum-typing
# tags: enum, ordering, TypeError
# gotcha: Plain Enum members don't support < or >; compare .value or use IntEnum.
# why: comparing priorities / levels
from enum import Enum

class Level(Enum):
    LOW = 1
    HIGH = 2

try:
    print(Level.LOW < Level.HIGH)
except TypeError as e:
    print("TypeError", e)
print(Level.LOW.value < Level.HIGH.value)
# expect:
# TypeError '<' not supported between instances of 'Level' and 'Level'
# True
