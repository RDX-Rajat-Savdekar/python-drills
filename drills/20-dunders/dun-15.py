# id: dun-15
# title: __getitem__ gives indexing
# section: 20-dunders
# tags: __getitem__, index, slice
# gotcha: obj[k] calls obj.__getitem__(k). Slices arrive as slice objects, so passing them on just works.
# why: Matrix, custom list or grid classes, SparseVector
class Grid:
    def __init__(self):
        self.a = [10, 20, 30]
    def __getitem__(self, i):
        return self.a[i]

g = Grid()
print(g[0], g[-1], g[0:2])
# expect:
# 10 30 [10, 20]
