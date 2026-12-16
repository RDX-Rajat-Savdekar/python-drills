# id: inh-08
# title: Method resolution order (MRO)
# section: 22-inheritance
# tags: MRO, __mro__
# gotcha: Python searches classes in __mro__ order: the class, then parents left to right, ending at object.
# why: multiple inheritance questions, predicting which method runs
class A: pass
class B(A): pass
class C(A): pass
class D(B, C): pass

print([k.__name__ for k in D.__mro__])
# expect:
# ['D', 'B', 'C', 'A', 'object']
