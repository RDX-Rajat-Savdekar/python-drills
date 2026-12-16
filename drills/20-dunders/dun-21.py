# id: dun-21
# title: __call__ makes an object callable
# section: 20-dunders
# tags: __call__, callable
# gotcha: obj(x) calls obj.__call__(x). That is how decorators and strategies can hold state.
# why: class-based decorators, strategy objects, callbacks with state
class Adder:
    def __init__(self, n):
        self.n = n
    def __call__(self, x):
        return x + self.n

add5 = Adder(5)
print(add5(10), callable(add5), callable(3))
print(list(map(add5, [1, 2])))
# expect:
# 15 True False
# [6, 7]
