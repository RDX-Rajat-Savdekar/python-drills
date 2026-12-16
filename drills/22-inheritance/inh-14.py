# id: inh-14
# title: abc.ABC and @abstractmethod
# section: 22-inheritance
# tags: abc, abstractmethod, TypeError
# gotcha: A class with an unimplemented abstract method cannot be instantiated: you get TypeError at construction.
# why: LLD interfaces (PaymentMethod, Vehicle, Notifier)
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self): ...

try:
    Shape()
except TypeError as e:
    print("TypeError", e)
# expect:
# TypeError Can't instantiate abstract class Shape without an implementation for abstract method 'area'
