# id: inh-24
# title: Overriding a class attribute
# section: 22-inheritance
# tags: class attribute, override, inheritance
# gotcha: Class attributes are inherited too. A subclass can shadow them, and self.attr finds the subclass version.
# why: constants like fee or rate per subclass
class Vehicle:
    rate = 1
    def cost(self, hours):
        return self.rate * hours
class Truck(Vehicle):
    rate = 5

print(Vehicle().cost(2), Truck().cost(2))
# expect:
# 2 10
