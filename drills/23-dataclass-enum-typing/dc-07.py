# id: dc-07
# title: frozen=True blocks assignment
# section: 23-dataclass-enum-typing
# tags: dataclass, frozen, FrozenInstanceError
# gotcha: frozen=True makes instances immutable: assigning a field raises FrozenInstanceError.
# why: value objects: Coordinate, Money, Position
from dataclasses import dataclass, FrozenInstanceError

@dataclass(frozen=True)
class P:
    x: int

p = P(1)
try:
    p.x = 5
except FrozenInstanceError:
    print("FrozenInstanceError")
print(p)
# expect:
# FrozenInstanceError
# P(x=1)
