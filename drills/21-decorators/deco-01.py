# id: deco-01
# title: Functions are values
# section: 21-decorators
# tags: first-class function, assignment
# gotcha: A function name is just a variable. You can assign, store and pass the function without calling it.
# why: key=func in sort, callbacks, dispatch tables
def hi():
    return "hi"

g = hi
print(g(), g is hi)
funcs = [hi, len]
print(funcs[1]("abc"))
# expect:
# hi True
# 3
