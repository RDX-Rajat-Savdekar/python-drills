# id: inh-10
# title: Cooperative super() in a diamond
# section: 22-inheritance
# tags: super, MRO, diamond
# gotcha: super() calls the next class in the MRO of the object, not the parent of the current class.
# why: advanced MRO and mixin questions
class A:
    def f(self): return ["A"]
class B(A):
    def f(self): return ["B"] + super().f()
class C(A):
    def f(self): return ["C"] + super().f()
class D(B, C):
    def f(self): return ["D"] + super().f()

print(D().f())
# expect:
# ['D', 'B', 'C', 'A']
