# id: inh-06
# title: super() in an overridden method
# section: 22-inheritance
# tags: super, extend
# gotcha: Use super().method() to extend the parent's behaviour instead of copying its code.
# why: calling base validation or logging in LLD overrides
class A:
    def info(self):
        return "A"
class B(A):
    def info(self):
        return super().info() + "B"

print(B().info())
# expect:
# AB
