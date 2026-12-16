# id: dun-22
# title: __add__ overloads +
# section: 20-dunders
# tags: __add__, operator overloading
# gotcha: a + b calls a.__add__(b). The method should return a new object, not mutate self.
# why: Vector, Money, Matrix, Fraction-style LLD classes
class V:
    def __init__(self, x, y):
        self.x, self.y = x, y
    def __add__(self, o):
        return V(self.x + o.x, self.y + o.y)
    def __repr__(self):
        return f"V({self.x}, {self.y})"

print(V(1, 2) + V(3, 4))
# expect:
# V(4, 6)
