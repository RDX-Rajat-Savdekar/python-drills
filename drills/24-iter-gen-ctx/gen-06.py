# id: gen-06
# title: Generators run lazily (print order)
# section: 24-iter-gen-ctx
# tags: generator, lazy, execution order
# gotcha: Code runs only up to the next yield on each next(); output interleaves with the consumer.
# why: tracing yield-based code in an interview
def gen():
    print("start")
    yield 1
    print("middle")
    yield 2
    print("end")

g = gen()
print("created")
print(next(g))
print(next(g))
# expect:
# created
# start
# 1
# middle
# 2
