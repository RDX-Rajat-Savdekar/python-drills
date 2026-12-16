# id: deco-12
# title: functools.wraps keeps the name
# section: 21-decorators
# tags: functools.wraps, __name__
# gotcha: Put @wraps(f) on the wrapper so the decorated function keeps its __name__ and docstring.
# why: every well-written decorator, interview best practice
from functools import wraps

def deco(f):
    @wraps(f)
    def wrapper(*a):
        return f(*a)
    return wrapper

@deco
def add(a, b):
    "adds"
    return a + b

print(add.__name__, add.__doc__)
# expect:
# add adds
