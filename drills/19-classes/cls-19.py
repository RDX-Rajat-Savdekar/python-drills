# id: cls-19
# title: hasattr, getattr, setattr
# section: 19-classes
# tags: getattr, setattr, hasattr
# gotcha: getattr(obj, name, default) never raises when you pass a default. Name is a string.
# why: dynamic dispatch, command handlers by name in LLD
class A:
    pass

a = A()
setattr(a, "x", 5)
print(hasattr(a, "x"), getattr(a, "x"))
print(getattr(a, "y", "none"), hasattr(a, "y"))
# expect:
# True 5
# none False
