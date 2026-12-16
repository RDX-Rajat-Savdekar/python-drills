# id: dc-18
# title: Dataclass fields() and mutability
# section: 23-dataclass-enum-typing
# tags: dataclass, fields, mutable, aliasing
# gotcha: Dataclass instances are mutable references: two names for one instance see each other's changes.
# why: shared Node/Account objects, aliasing bugs
from dataclasses import dataclass, fields

@dataclass
class Acct:
    bal: int

a = Acct(10)
b = a
b.bal += 5
print(a.bal, [f.name for f in fields(a)])
# expect:
# 15 ['bal']
