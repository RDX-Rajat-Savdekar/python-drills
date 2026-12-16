# id: inh-13
# title: Base class raising NotImplementedError
# section: 22-inheritance
# tags: NotImplementedError, base class
# gotcha: A base method that raises NotImplementedError forces subclasses to override it, but only fails when called.
# why: simple interfaces without abc in interviews
class Shape:
    def area(self):
        raise NotImplementedError

class Sq(Shape):
    pass

try:
    Sq().area()
except NotImplementedError:
    print("NotImplementedError")
# expect:
# NotImplementedError
