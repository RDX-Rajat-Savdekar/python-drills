# id: dc-11
# title: unsafe_hash=True
# section: 23-dataclass-enum-typing
# tags: dataclass, unsafe_hash
# gotcha: unsafe_hash=True adds __hash__ without freezing; mutating a field afterwards breaks set lookups.
# why: reading code that hashes mutable models
from dataclasses import dataclass

@dataclass(unsafe_hash=True)
class P:
    x: int

p = P(1)
s = {p}
p.x = 2
print(p in s, P(1) in s)
# expect:
# False False
