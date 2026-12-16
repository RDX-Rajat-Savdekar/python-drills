# id: dun-06
# title: Defining __eq__ removes __hash__
# section: 20-dunders
# tags: __eq__, __hash__, set, unhashable
# gotcha: A class that defines __eq__ without __hash__ gets __hash__ = None and cannot go in a set or dict.
# why: Point in a visited set, objects as dict keys
class P:
    def __init__(self, x):
        self.x = x
    def __eq__(self, other):
        return self.x == other.x

print(P.__hash__)
try:
    s = {P(1)}
except TypeError:
    print("TypeError")
# expect:
# None
# TypeError
