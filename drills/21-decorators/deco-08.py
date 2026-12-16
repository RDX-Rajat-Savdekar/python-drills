# id: deco-08
# title: A wrapper must pass arguments through
# section: 21-decorators
# tags: *args, **kwargs, wrapper, return
# gotcha: Use *args, **kwargs and return the result. Forgetting return makes the decorated function return None.
# why: any general-purpose decorator
def twice(f):
    def wrapper(*args, **kwargs):
        f(*args, **kwargs)
        return f(*args, **kwargs)
    return wrapper

@twice
def add(a, b=0):
    print("add")
    return a + b

print(add(1, b=2))
# expect:
# add
# add
# 3
