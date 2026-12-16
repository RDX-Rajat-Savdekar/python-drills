# id: inh-25
# title: Rebinding a class attribute on a subclass
# section: 22-inheritance
# tags: class attribute, inheritance, trap
# gotcha: Assigning B.n makes B's own attribute. After that, changes to A.n no longer reach B.
# why: counters or registries shared by a hierarchy
class A:
    n = 1
class B(A):
    pass

B.n = 5
print(A.n, B.n)
A.n = 9
print(A.n, B.n)
# expect:
# 1 5
# 9 5
