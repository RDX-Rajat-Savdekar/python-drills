# id: deco-07
# title: The @ syntax is sugar
# section: 21-decorators
# tags: decorator, @ syntax
# gotcha: @deco above def f is exactly f = deco(f), applied once at definition time.
# why: reading decorated functions, class methods, Flask-like code
def shout(f):
    def wrapper():
        return f().upper() + "!"
    return wrapper

@shout
def hello():
    return "hello"

print(hello())
# expect:
# HELLO!
