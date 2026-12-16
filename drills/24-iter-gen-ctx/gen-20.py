# id: gen-20
# title: @contextmanager
# section: 24-iter-gen-ctx
# tags: contextlib, contextmanager, yield
# gotcha: In @contextmanager the code before yield is __enter__ and after is __exit__; use try/finally around yield.
# why: timers, temporary state, lock helpers
from contextlib import contextmanager

@contextmanager
def tag(name):
    print("<" + name + ">")
    try:
        yield name
    finally:
        print("</" + name + ">")

with tag("b") as t:
    print("hi", t)
# expect:
# <b>
# hi b
# </b>
