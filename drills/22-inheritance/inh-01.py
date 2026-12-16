# id: inh-01
# title: Subclass and override
# section: 22-inheritance
# tags: inheritance, override
# gotcha: A subclass inherits everything and replaces any method it redefines. Lookup starts at the object's own class.
# why: Vehicle/Car, Shape/Circle, every LLD hierarchy
class Animal:
    def speak(self):
        return "..."
class Dog(Animal):
    def speak(self):
        return "woof"

print(Animal().speak(), Dog().speak())
# expect:
# ... woof
