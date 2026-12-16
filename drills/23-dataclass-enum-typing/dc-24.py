# id: dc-24
# title: auto() assigns values
# section: 23-dataclass-enum-typing
# tags: enum, auto
# gotcha: auto() numbers members 1, 2, 3 in definition order, so you don't hand-pick values.
# why: state machines, vending machine states
from enum import Enum, auto

class State(Enum):
    IDLE = auto()
    HAS_COIN = auto()
    DISPENSE = auto()

print([(s.name, s.value) for s in State])
# expect:
# [('IDLE', 1), ('HAS_COIN', 2), ('DISPENSE', 3)]
