# id: dun-04
# title: Default == is identity
# section: 20-dunders
# tags: __eq__, identity
# gotcha: Without __eq__, == compares identity, so two equal-looking objects are not equal.
# why: Point as a value, duplicates in a list or set, "is it the same node"
class P:
    def __init__(self, x):
        self.x = x

a, b = P(1), P(1)
print(a == b, a == a, a is b)
print(a in [b], a in [a])
# expect:
# False True False
# False True
