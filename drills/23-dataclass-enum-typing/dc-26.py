# id: dc-26
# title: Enum with methods and fields
# section: 23-dataclass-enum-typing
# tags: enum, methods, tuple value
# gotcha: An Enum is a class: give it methods, or tuple values unpacked into attributes via __init__.
# why: Direction.turn_right, Planet, Coin(value)
from enum import Enum

class Dir(Enum):
    N = (0, -1)
    E = (1, 0)

    def dx(self):
        return self.value[0]

print(Dir.E.dx(), Dir.N.value)
print(Dir((1, 0)))
# expect:
# 1 (0, -1)
# Dir.E
