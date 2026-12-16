# id: deco-15
# title: A decorator that keeps state
# section: 21-decorators
# tags: decorator, closure, state
# gotcha: Attach state to the wrapper or use a closure variable. Each decorated function gets its own state.
# why: call counting, rate limiting, memoization by hand
def count(f):
    def wrapper(*a):
        wrapper.calls += 1
        return f(*a)
    wrapper.calls = 0
    return wrapper

@count
def f(x):
    return x

f(1); f(2)
print(f.calls)
# expect:
# 2
