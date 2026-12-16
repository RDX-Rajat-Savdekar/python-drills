# id: deco-04
# title: A closure captures a variable
# section: 21-decorators
# tags: closure, nonlocal
# gotcha: A closure sees the outer variable, not a copy. To rebind it from the inner function use nonlocal.
# why: counters, memo caches, every decorator that keeps state
def counter():
    n = 0
    def inc():
        nonlocal n
        n += 1
        return n
    return inc

c = counter()
print(c(), c(), c())
# expect:
# 1 2 3
