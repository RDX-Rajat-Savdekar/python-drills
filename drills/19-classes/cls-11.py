# id: cls-11
# title: @classmethod as alternate constructor
# section: 19-classes
# tags: classmethod, cls, constructor
# gotcha: A classmethod gets the class as cls, so cls(...) builds an instance. Subclasses get their own type.
# why: Point.from_string, Money.from_cents, factory methods in LLD
class Point:
    def __init__(self, x, y):
        self.x, self.y = x, y
    @classmethod
    def from_str(cls, s):
        x, y = s.split(",")
        return cls(int(x), int(y))

p = Point.from_str("3,4")
print(p.x, p.y)
# expect:
# 3 4
