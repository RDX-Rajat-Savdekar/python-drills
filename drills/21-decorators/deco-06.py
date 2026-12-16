# id: deco-06
# title: A decorator by hand
# section: 21-decorators
# tags: decorator, wrapper
# gotcha: A decorator is a function that takes a function and returns a new function that wraps it.
# why: understanding @ syntax, reading any decorated code
def shout(f):
    def wrapper():
        return f().upper() + "!"
    return wrapper

def hello():
    return "hello"

hello = shout(hello)
print(hello())
# expect:
# HELLO!
