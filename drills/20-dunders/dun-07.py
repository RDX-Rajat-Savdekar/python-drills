# id: dun-07
# title: __hash__ must agree with __eq__
# section: 20-dunders
# tags: __hash__, __eq__, set, dict key
# gotcha: Equal objects must have equal hashes. Hash the same fields that __eq__ compares.
# why: visited sets of Point or State objects, dict keys, dedupe
class P:
    def __init__(self, x, y):
        self.x, self.y = x, y
    def __eq__(self, o):
        return (self.x, self.y) == (o.x, o.y)
    def __hash__(self):
        return hash((self.x, self.y))

s = {P(1, 2), P(1, 2), P(3, 4)}
print(len(s), P(1, 2) in s)
d = {P(0, 0): "origin"}
print(d[P(0, 0)])
# expect:
# 2 True
# origin
