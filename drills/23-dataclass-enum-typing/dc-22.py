# id: dc-22
# title: Compare enums with is or ==
# section: 23-dataclass-enum-typing
# tags: enum, identity, ==
# gotcha: Members are singletons so == and `is` agree; a member is NOT equal to its raw value.
# why: if state == State.IDLE branches in LLD
from enum import Enum

class State(Enum):
    IDLE = 0
    BUSY = 1

s = State.IDLE
print(s is State.IDLE, s == State.IDLE)
print(s == 0, s.value == 0)
# expect:
# True True
# False True
