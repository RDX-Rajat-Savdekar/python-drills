# id: dun-16
# title: __getitem__ makes a class iterable
# section: 20-dunders
# tags: __getitem__, iteration, IndexError
# gotcha: Without __iter__, for loops fall back to calling __getitem__(0), (1), ... until IndexError.
# why: why a class with only __getitem__ works in for, list(), in
class Row:
    def __getitem__(self, i):
        if i >= 3:
            raise IndexError
        return i * 10

print(list(Row()))
print(30 in Row(), 20 in Row())
# expect:
# [0, 10, 20]
# False True
