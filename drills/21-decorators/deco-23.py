# id: deco-23
# title: Decorators run at definition time
# section: 21-decorators
# tags: decorator, definition time
# gotcha: The decorator itself runs once when def is executed, not on each call. Only the wrapper runs per call.
# why: predicting print order in decorator questions
def deco(f):
    print("decorating", f.__name__)
    def wrapper():
        print("calling")
        return f()
    return wrapper

@deco
def go():
    return 1

print("defined")
go()
# expect:
# decorating go
# defined
# calling
