# id: cls-06
# title: Class attribute shared by all instances
# section: 19-classes
# tags: class attribute
# gotcha: An attribute defined in the class body is shared by every instance and the class itself.
# why: constants like MAX_SIZE, counters, LLD configuration
class Car:
    wheels = 4

a = Car()
b = Car()
print(a.wheels, b.wheels, Car.wheels)
Car.wheels = 6
print(a.wheels, b.wheels)
# expect:
# 4 4 4
# 6 6
