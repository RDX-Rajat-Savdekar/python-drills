# id: gen-35
# title: return in finally overrides
# section: 24-iter-gen-ctx
# tags: finally, return, override
# gotcha: A return inside finally wins over the try's return and even swallows an exception.
# why: interview trick question
def f():
    try:
        return "try"
    finally:
        return "finally"

def g():
    try:
        raise ValueError
    finally:
        return "swallowed"

print(f(), g())
# expect:
# finally swallowed
