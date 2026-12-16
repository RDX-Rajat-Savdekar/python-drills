# id: cls-24
# title: A class holding a dict
# section: 19-classes
# tags: encapsulation, methods, state
# gotcha: Methods should mutate self's state, then return something useful. Forgetting return gives None.
# why: Wishlist, InMemoryFileSystem, ParkingLot, RateLimiter
class Wishlist:
    def __init__(self):
        self.items = {}
    def add(self, name, price):
        self.items[name] = price
    def total(self):
        return sum(self.items.values())

w = Wishlist()
w.add("pen", 3)
w.add("book", 10)
print(w.total(), w.add("cup", 1))
# expect:
# 13 None
