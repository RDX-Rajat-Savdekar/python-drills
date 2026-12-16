# id: dc-21
# title: Lookup failure raises ValueError / KeyError
# section: 23-dataclass-enum-typing
# tags: enum, ValueError, KeyError
# gotcha: Color(99) raises ValueError (by value); Color['PINK'] raises KeyError (by name).
# why: parsing user input into a status
from enum import Enum

class Color(Enum):
    RED = 1

try:
    Color(99)
except ValueError as e:
    print("ValueError", e)
try:
    Color["PINK"]
except KeyError as e:
    print("KeyError", e)
# expect:
# ValueError 99 is not a valid Color
# KeyError 'PINK'
