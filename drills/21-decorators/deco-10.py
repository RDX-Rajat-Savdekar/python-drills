# id: deco-10
# title: A logging decorator
# section: 21-decorators
# tags: decorator, logging
# gotcha: A logging decorator runs code before and after f, and returns f's result unchanged.
# why: logging, timing, access checks in LLD and system questions
def log(f):
    def wrapper(*args):
        print("call", f.__name__, args)
        result = f(*args)
        print("done", result)
        return result
    return wrapper

@log
def add(a, b):
    return a + b

add(2, 3)
# expect:
# call add (2, 3)
# done 5
