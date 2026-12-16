# id: inh-15
# title: Subclass must implement all abstract methods
# section: 22-inheritance
# tags: abc, abstractmethod
# gotcha: A subclass is concrete only when every abstract method is overridden. Missing even one still raises TypeError.
# why: designing with ABC in LLD rounds
from abc import ABC, abstractmethod

class S(ABC):
    @abstractmethod
    def a(self): ...
    @abstractmethod
    def b(self): ...
class Half(S):
    def a(self): return 1
class Full(Half):
    def b(self): return 2

try:
    Half()
except TypeError:
    print("Half fails")
print(Full().a(), Full().b())
# expect:
# Half fails
# 1 2
