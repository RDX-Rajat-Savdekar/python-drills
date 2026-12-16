# id: deco-03
# title: Returning a function
# section: 21-decorators
# tags: closure, factory
# gotcha: A function can build and return another function. The inner one remembers the outer variables.
# why: makers like make_counter, make_adder, decorators
def make_adder(n):
    def add(x):
        return x + n
    return add

add3 = make_adder(3)
print(add3(10), make_adder(100)(1))
# expect:
# 13 101
