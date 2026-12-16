# id: dc-35
# title: NamedTuple vs dataclass
# section: 23-dataclass-enum-typing
# tags: NamedTuple, dataclass, contrast
# gotcha: NamedTuple equals a plain tuple and unpacks; a dataclass does not equal a tuple and is mutable.
# why: choosing a record type in an LLD answer
from typing import NamedTuple
from dataclasses import dataclass

class A(NamedTuple):
    x: int

@dataclass
class B:
    x: int

print(A(1) == (1,), B(1) == (1,))
a = A(1)
try:
    a.x = 2
except AttributeError:
    print("AttributeError")
b = B(1)
b.x = 2
print(b)
# expect:
# True False
# AttributeError
# B(x=2)
