# id: inh-03
# title: super().__init__ runs the parent setup
# section: 22-inheritance
# tags: super, __init__
# gotcha: A subclass __init__ must call super().__init__(...) to get the parent's attributes.
# why: LLD subclasses (Car(Vehicle), SavingsAccount(Account))
class A:
    def __init__(self, name):
        self.name = name
class B(A):
    def __init__(self, name, age):
        super().__init__(name)
        self.age = age

b = B("sam", 3)
print(b.name, b.age)
# expect:
# sam 3
