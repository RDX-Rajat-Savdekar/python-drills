# id: deco-11
# title: A decorator hides the function's name
# section: 21-decorators
# tags: __name__, wraps, trap
# gotcha: After decoration, f.__name__ is the wrapper's name, which makes debugging and docs confusing.
# why: debugging stack traces, introspection
def deco(f):
    def wrapper(*a):
        return f(*a)
    return wrapper

@deco
def add(a, b):
    "adds"
    return a + b

print(add.__name__, add.__doc__)
# expect:
# wrapper None
