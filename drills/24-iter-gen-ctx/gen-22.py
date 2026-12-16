# id: gen-22
# title: Multiple with items
# section: 24-iter-gen-ctx
# tags: with, multiple context managers
# gotcha: with A() as a, B() as b enters left to right and exits in reverse order.
# why: two locks, two files, nested resources
from contextlib import contextmanager

@contextmanager
def res(n):
    print("in", n)
    yield
    print("out", n)

with res(1), res(2):
    print("body")
# expect:
# in 1
# in 2
# body
# out 2
# out 1
