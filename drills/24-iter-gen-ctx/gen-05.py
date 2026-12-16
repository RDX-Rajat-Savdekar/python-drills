# id: gen-05
# title: Generator function with yield
# section: 24-iter-gen-ctx
# tags: generator, yield
# gotcha: A function with yield returns a generator object; no body code runs until you ask for a value.
# why: lazy sequences, tree traversals with yield
def count_up():
    yield 1
    yield 2

g = count_up()
print(type(g).__name__)
print(next(g), next(g))
print(list(count_up()))
# expect:
# generator
# 1 2
# [1, 2]
