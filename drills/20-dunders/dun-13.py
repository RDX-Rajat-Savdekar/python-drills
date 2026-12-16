# id: dun-13
# title: __len__ gives len() and truthiness
# section: 20-dunders
# tags: __len__, len, truthiness
# gotcha: With __len__ and no __bool__, an object is falsy exactly when its len() is 0.
# why: if not stack, if queue, custom collections in LLD
class Bag:
    def __init__(self, items):
        self.items = items
    def __len__(self):
        return len(self.items)

print(len(Bag([1, 2])), bool(Bag([1])), bool(Bag([])))
if not Bag([]):
    print("empty")
# expect:
# 2 True False
# empty
