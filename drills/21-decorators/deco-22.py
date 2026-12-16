# id: deco-22
# title: A decorator can be a class
# section: 21-decorators
# tags: class decorator, __call__
# gotcha: A class with __init__(self, f) and __call__ works as a decorator, with state stored on self.
# why: call counters, stateful decorators in interviews
class Count:
    def __init__(self, f):
        self.f = f
        self.n = 0
    def __call__(self, *a):
        self.n += 1
        return self.f(*a)

@Count
def sq(x):
    return x * x

sq(2); print(sq(3), sq.n)
# expect:
# 9 2
