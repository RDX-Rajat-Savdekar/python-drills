# id: inh-09
# title: MRO decides which method runs
# section: 22-inheritance
# tags: MRO, diamond, multiple inheritance
# gotcha: In a diamond, D(B, C) uses B's method first, then C's, then A's. The first match wins.
# why: diamond problem questions
class A:
    def f(self): return "A"
class B(A): pass
class C(A):
    def f(self): return "C"
class D(B, C): pass

print(D().f())
# expect:
# C
