# id: inh-12
# title: Polymorphism: same call, different behaviour
# section: 22-inheritance
# tags: polymorphism, override, list
# gotcha: Call the same method on each object. The object's own class decides what runs, not the caller.
# why: shapes area, payment methods, notification senders, LLD strategy/state
class Circle:
    def area(self): return 3
class Square:
    def area(self): return 4
class Tri:
    def area(self): return 2

print([s.area() for s in [Circle(), Square(), Tri()]])
# expect:
# [3, 4, 2]
