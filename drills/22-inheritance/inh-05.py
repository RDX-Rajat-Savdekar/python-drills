# id: inh-05
# title: Parent __init__ runs by default
# section: 22-inheritance
# tags: __init__, inheritance
# gotcha: If the subclass defines no __init__, the parent's __init__ runs automatically with the same arguments.
# why: reading hierarchies with minimal subclasses
class A:
    def __init__(self, n):
        self.n = n
class B(A):
    pass

print(B(5).n)
# expect:
# 5
