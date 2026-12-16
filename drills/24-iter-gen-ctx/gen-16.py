# id: gen-16
# title: send() and generator return value
# section: 24-iter-gen-ctx
# tags: generator, send, return, StopIteration.value
# gotcha: A generator's return value is carried on StopIteration.value; send() feeds a value into yield.
# why: reading coroutine-style code; rare in interviews
# level: extra
def g():
    x = yield 1
    print("got", x)
    return "bye"

it = g()
print(next(it))
try:
    it.send("hi")
except StopIteration as e:
    print(e.value)
# expect:
# 1
# got hi
# bye
