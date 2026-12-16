# id: deco-13
# title: Decorator with arguments: three levels
# section: 21-decorators
# tags: decorator factory, arguments
# gotcha: @deco(3) calls deco(3) first, which must return the real decorator. So: factory, decorator, wrapper.
# why: @retry(3), @rate_limit(5), @cache(maxsize=...)
def repeat(n):
    def deco(f):
        def wrapper(*a):
            for _ in range(n):
                result = f(*a)
            return result
        return wrapper
    return deco

@repeat(3)
def hi(name):
    print("hi", name)

hi("sam")
# expect:
# hi sam
# hi sam
# hi sam
