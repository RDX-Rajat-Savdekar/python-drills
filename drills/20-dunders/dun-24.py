# id: dun-24
# title: More operators: __mul__, __neg__, __sub__
# section: 20-dunders
# tags: __mul__, __neg__, __sub__
# gotcha: Each operator has its own dunder. Define only the ones the class needs, and return NotImplemented for bad types.
# why: Fraction, Complex, Vector LLD classes
class V:
    def __init__(self, n):
        self.n = n
    def __mul__(self, k):
        return V(self.n * k)
    def __neg__(self):
        return V(-self.n)
    def __sub__(self, o):
        return V(self.n - o.n)

print((V(3) * 2).n, (-V(3)).n, (V(5) - V(2)).n)
# expect:
# 6 -3 3
