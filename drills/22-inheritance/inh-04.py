# id: inh-04
# title: Forgetting super().__init__
# section: 22-inheritance
# tags: super, __init__, trap
# gotcha: If a subclass defines __init__ and skips super().__init__, the parent's attributes are never set.
# why: classic AttributeError bug in inheritance code
class A:
    def __init__(self):
        self.x = 1
class B(A):
    def __init__(self):
        self.y = 2

b = B()
print(b.y, hasattr(b, "x"))
# expect:
# 2 False
