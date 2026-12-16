# id: deco-14
# title: Stacked decorators apply bottom-up
# section: 21-decorators
# tags: decorator, stacking, order
# gotcha: Decorators apply from the one closest to def upward, but the outermost runs first when called.
# why: reading frameworks with several decorators
def A(f):
    return lambda: "A(" + f() + ")"
def B(f):
    return lambda: "B(" + f() + ")"

@A
@B
def hi():
    return "hi"

print(hi())
# expect:
# A(B(hi))
