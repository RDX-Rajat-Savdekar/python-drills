# id: inh-20
# title: Protocol is not enforced at runtime
# section: 22-inheritance
# tags: Protocol, runtime_checkable
# gotcha: A Protocol does not block bad objects at runtime. @runtime_checkable allows isinstance on method names only.
# why: knowing what Protocol does and does not guarantee
from typing import Protocol, runtime_checkable

@runtime_checkable
class Speaker(Protocol):
    def speak(self): ...

class Dog:
    def speak(self): return "woof"
class Rock: pass

print(isinstance(Dog(), Speaker), isinstance(Rock(), Speaker))
# expect:
# True False
