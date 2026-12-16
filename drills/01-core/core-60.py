# id: core-60
# title: Functions are values
# section: 01-core
# tags: function, first-class, dict
# gotcha: A function name is just a variable holding a function, so you can store and pass it.
# why: Evaluate Reverse Polish Notation, Basic Calculator, command tables in LLD
def add(a, b):
    return a + b

ops = {"+": add, "*": lambda a, b: a * b}
print(ops["+"](2, 3), ops["*"](2, 3))
f = add
print(f(1, 1), f.__name__)
print(sorted([3, 1, 2], key=lambda x: -x))
# expect:
# 5 6
# 2 add
# [3, 2, 1]
