# id: dun-27
# title: key= instead of __lt__
# section: 20-dunders
# tags: sorted, key, lambda
# gotcha: For one-off ordering, sort with key=lambda instead of adding __lt__ to the class.
# why: sorting people by age, intervals by start (see 14-intervals-sorting)
class P:
    def __init__(self, n, a):
        self.n, self.a = n, a

ps = [P("x", 30), P("y", 20)]
print([p.n for p in sorted(ps, key=lambda p: p.a)])
# expect:
# ['y', 'x']
