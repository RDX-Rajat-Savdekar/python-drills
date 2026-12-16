# id: dc-09
# title: Default dataclass is unhashable
# section: 23-dataclass-enum-typing
# tags: dataclass, hash, set, TypeError
# gotcha: A normal @dataclass defines __eq__ and sets __hash__ to None, so it can't go in a set or dict key.
# why: visited sets of Position/Cell objects
from dataclasses import dataclass

@dataclass
class P:
    x: int
    y: int

try:
    seen = {P(0, 0)}
except TypeError:
    print("TypeError: unhashable")
# expect:
# TypeError: unhashable
