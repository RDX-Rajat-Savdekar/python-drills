# id: dun-03
# title: A useful __repr__
# section: 20-dunders
# tags: __repr__, f-string
# gotcha: Write __repr__ so it looks like the constructor call. If only one dunder exists, define __repr__.
# why: debugging nodes, expected output in tests
class Point:
    def __init__(self, x, y):
        self.x, self.y = x, y
    def __repr__(self):
        return f"Point({self.x}, {self.y})"

print(Point(1, 2))
print([Point(1, 2)])
# expect:
# Point(1, 2)
# [Point(1, 2)]
