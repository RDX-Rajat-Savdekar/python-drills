# id: dun-28
# title: Dunders are looked up on the class
# section: 20-dunders
# tags: dunder, protocol
# gotcha: Call len(x), not x.__len__(). Python looks dunders up on the class, never on the instance.
# why: understanding why attaching __len__ to one instance does nothing
class A:
    def __len__(self):
        return 3

a = A()
print(len(a), a.__len__())
a.__len__ = lambda: 99
print(len(a))
# expect:
# 3 3
# 3
