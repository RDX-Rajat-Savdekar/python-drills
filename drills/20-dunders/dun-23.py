# id: dun-23
# title: __radd__ lets sum() work
# section: 20-dunders
# tags: __radd__, sum, operator overloading
# gotcha: sum() starts at 0, so 0 + obj needs __radd__ or you get TypeError. Pass start= as an alternative.
# why: summing Money or Vector objects
class M:
    def __init__(self, n):
        self.n = n
    def __add__(self, o):
        return M(self.n + (o.n if isinstance(o, M) else o))
    __radd__ = __add__

try:
    sum([M(1)])
    print("ok")
except TypeError:
    print("TypeError")
print(sum([M(1), M(2)]).n)
# expect:
# ok
# 3
