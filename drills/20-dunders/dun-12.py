# id: dun-12
# title: total_ordering fills in the rest
# section: 20-dunders
# tags: functools.total_ordering, __lt__, __eq__
# gotcha: Give total_ordering __eq__ and one of <, <=, >, >=. It derives the others.
# why: comparable LLD value classes (Version, Card, Priority)
from functools import total_ordering

@total_ordering
class V:
    def __init__(self, n):
        self.n = n
    def __eq__(self, o):
        return self.n == o.n
    def __lt__(self, o):
        return self.n < o.n

print(V(1) < V(2), V(2) >= V(2), V(3) > V(2))
# expect:
# True True True
