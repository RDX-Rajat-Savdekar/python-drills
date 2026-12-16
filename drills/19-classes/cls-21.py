# id: cls-21
# title: isinstance and type
# section: 19-classes
# tags: isinstance, type
# gotcha: Prefer isinstance(x, T): it also accepts subclasses. type(x) == T matches the exact type only.
# why: validating inputs, nested list flatten, LLD dispatch
class A: pass
class B(A): pass

b = B()
print(isinstance(b, A), type(b) == A, type(b) == B)
print(isinstance(3, (int, str)), isinstance(True, int))
# expect:
# True False True
# True True
