# id: dc-10
# title: frozen=True makes it hashable
# section: 23-dataclass-enum-typing
# tags: dataclass, frozen, hash, set, dict key
# gotcha: frozen=True (with eq) generates __hash__ from the fields: equal values collapse in sets and dict keys.
# why: visited cells, Number of Islands, memo keys
from dataclasses import dataclass

@dataclass(frozen=True)
class P:
    x: int
    y: int

seen = {P(0, 0), P(0, 0), P(1, 0)}
d = {P(2, 2): "goal"}
print(len(seen), d[P(2, 2)])
# expect:
# 2 goal
