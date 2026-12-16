# id: cls-23
# title: Everything is an object
# section: 19-classes
# tags: object model, functions, type
# gotcha: Functions and classes are objects too: you can pass them around, store them, and give them attributes.
# why: decorators, dispatch dicts, factories, callbacks
def f():
    return 1

f.calls = 5
print(f.calls, type(f).__name__)
class A: pass
print(type(A).__name__, type(3).__name__)
ops = {"make": A}
print(type(ops["make"]()).__name__)
# expect:
# 5 function
# type int
# A
