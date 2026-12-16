# id: dun-08
# title: Mutating a hashed field
# section: 20-dunders
# tags: __hash__, mutable, trap
# gotcha: If a field used in __hash__ changes after insertion, the object is lost in its set or dict.
# why: why keys should be immutable (tuples, frozen objects)
class P:
    def __init__(self, x):
        self.x = x
    def __eq__(self, o):
        return self.x == o.x
    def __hash__(self):
        return hash(self.x)

p = P(1)
s = {p}
p.x = 2
print(p in s, len(s))
# expect:
# False 1
