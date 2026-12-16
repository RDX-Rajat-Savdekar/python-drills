# id: deco-09
# title: Forgetting return in the wrapper
# section: 21-decorators
# tags: decorator, return, trap
# gotcha: If the wrapper calls f(...) but does not return it, every decorated call quietly returns None.
# why: bugs in logging or timing decorators
def log(f):
    def wrapper(*a):
        f(*a)
    return wrapper

@log
def add(a, b):
    return a + b

print(add(1, 2))
# expect:
# None
