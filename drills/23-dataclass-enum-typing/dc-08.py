# id: dc-08
# title: dataclasses.replace copies with changes
# section: 23-dataclass-enum-typing
# tags: dataclass, replace, immutability
# gotcha: replace builds a new instance with some fields changed; the original is untouched.
# why: immutable state updates in LLD (frozen Order)
from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Order:
    id: int
    status: str

o = Order(1, "new")
o2 = replace(o, status="paid")
print(o, o2)
# expect:
# Order(id=1, status='new') Order(id=1, status='paid')
