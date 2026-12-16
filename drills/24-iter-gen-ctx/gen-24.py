# id: gen-24
# title: raise and built-in exceptions
# section: 24-iter-gen-ctx
# tags: raise, ValueError, KeyError, IndexError
# gotcha: Know the common ones: KeyError (dict), IndexError (list), ValueError (bad value), TypeError, ZeroDivisionError.
# why: reading error handling in LLD code
for f in (lambda: {}["k"], lambda: [][0], lambda: int("x"), lambda: 1 / 0, lambda: None + 1):
    try:
        f()
    except Exception as e:
        print(type(e).__name__)
# expect:
# KeyError
# IndexError
# ValueError
# ZeroDivisionError
# TypeError
