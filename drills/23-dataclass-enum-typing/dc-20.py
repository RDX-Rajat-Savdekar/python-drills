# id: dc-20
# title: Iterate, look up and count members
# section: 23-dataclass-enum-typing
# tags: enum, iteration, lookup
# gotcha: list(Enum) gives members in definition order; Color(1) looks up by value, Color['RED'] by name.
# why: looping over all states, parsing a status string
from enum import Enum

class Color(Enum):
    RED = 1
    GREEN = 2
    BLUE = 3

print([c.name for c in Color], len(Color))
print(Color(2), Color["BLUE"])
# expect:
# ['RED', 'GREEN', 'BLUE'] 3
# Color.GREEN Color.BLUE
