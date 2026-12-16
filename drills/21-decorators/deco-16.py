# id: deco-16
# title: Memoize by hand
# section: 21-decorators
# tags: memoization, decorator, dict
# gotcha: A dict in the closure maps args to results. Arguments must be hashable to be used as a key.
# why: fibonacci, climbing stairs, any recursion with repeated calls
def memo(f):
    seen = {}
    def wrapper(n):
        if n not in seen:
            seen[n] = f(n)
        return seen[n]
    return wrapper

@memo
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)

print(fib(30))
# expect:
# 832040
