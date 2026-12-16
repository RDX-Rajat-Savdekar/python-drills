# id: inh-07
# title: Calling the parent method explicitly
# section: 22-inheritance
# tags: super, Parent.method
# gotcha: Parent.m(self) works but hard-codes the parent. super() follows the MRO and is safer with many bases.
# why: reading older code, understanding super()
class A:
    def hi(self):
        return "A"
class B(A):
    def hi(self):
        return A.hi(self) + "B"

print(B().hi())
# expect:
# AB
