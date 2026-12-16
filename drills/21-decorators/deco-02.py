# id: deco-02
# title: Passing a function as an argument
# section: 21-decorators
# tags: higher-order, callback
# gotcha: Pass f, not f(). With parentheses you pass the result, not the function.
# why: sorted(key=), map, filter, callbacks, strategy pattern
def apply(f, x):
    return f(x)

def double(n):
    return n * 2

print(apply(double, 4))
print(apply(len, "abcd"))
# expect:
# 8
# 4
