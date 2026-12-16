# id: inh-27
# title: Subclass can add new methods
# section: 22-inheritance
# tags: inheritance, extend
# gotcha: A subclass can add methods but a parent reference cannot call them. The call is on the object's real type.
# why: Employee/Manager style hierarchies
class A: pass
class B(A):
    def extra(self): return "extra"

x = B()
print(x.extra())
try:
    A().extra()
except AttributeError:
    print("AttributeError")
# expect:
# extra
# AttributeError
