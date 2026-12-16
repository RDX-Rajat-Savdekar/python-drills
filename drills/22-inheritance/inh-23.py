# id: inh-23
# title: A mixin adds one capability
# section: 22-inheritance
# tags: mixin, multiple inheritance
# gotcha: A mixin is a small class with no state of its own that you list first in the bases to add methods.
# why: LoggingMixin, SerializableMixin in LLD codebases
class LogMixin:
    def log(self, msg):
        return f"[{type(self).__name__}] {msg}"

class Base:
    pass

class Service(LogMixin, Base):
    pass

print(Service().log("up"))
print([k.__name__ for k in Service.__mro__])
# expect:
# [Service] up
# ['Service', 'LogMixin', 'Base', 'object']
