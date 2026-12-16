# id: inh-16
# title: ABC with concrete methods
# section: 22-inheritance
# tags: abc, template method
# gotcha: An abstract base can mix concrete methods with abstract hooks. Concrete ones call the abstract ones via self.
# why: template method pattern in LLD
from abc import ABC, abstractmethod

class Report(ABC):
    @abstractmethod
    def body(self): ...
    def render(self):
        return "[" + self.body() + "]"

class Hello(Report):
    def body(self):
        return "hello"

print(Hello().render())
# expect:
# [hello]
