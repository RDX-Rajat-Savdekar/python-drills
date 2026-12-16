# id: dun-05
# title: __eq__ compares by value
# section: 20-dunders
# tags: __eq__, isinstance
# gotcha: Return NotImplemented, not False, for other types. Python then tries the other side.
# why: value objects (Point, Money), list.index, "in" on lists
class P:
    def __init__(self, x):
        self.x = x
    def __eq__(self, other):
        if not isinstance(other, P):
            return NotImplemented
        return self.x == other.x

print(P(1) == P(1), P(1) == P(2), P(1) == 1)
print(P(1) in [P(1)])
# expect:
# True False False
# True
