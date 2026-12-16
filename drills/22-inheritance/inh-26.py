# id: inh-26
# title: Call super().__init__ first
# section: 22-inheritance
# tags: super, __init__, order
# gotcha: Call super().__init__ before using attributes the parent sets. Calling it last can break earlier lines.
# why: debugging AttributeError in subclasses
class A:
    def __init__(self):
        self.x = 1
class B(A):
    def __init__(self):
        super().__init__()
        self.y = self.x + 1

print(B().y)
# expect:
# 2
