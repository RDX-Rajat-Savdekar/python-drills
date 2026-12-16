# id: cls-01
# title: A class and its instances
# section: 19-classes
# tags: class, instance, object
# gotcha: A class is a blueprint; every call like Dog() builds a separate new object from it.
# why: every LLD problem (ParkingLot, Wishlist, LRUCache), ListNode, TreeNode
class Dog:
    pass

a = Dog()
b = Dog()
print(a is b)
print(type(a).__name__)
# expect:
# False
# Dog
