# id: inh-11
# title: isinstance and issubclass with subclasses
# section: 22-inheritance
# tags: isinstance, issubclass
# gotcha: isinstance(obj, Parent) is True for any subclass instance. type(obj) == Parent is not.
# why: dispatch on type, validating arguments
class A: pass
class B(A): pass

b = B()
print(isinstance(b, A), isinstance(b, B), isinstance(A(), B))
print(issubclass(B, A), type(b) == A)
# expect:
# True True False
# True False
