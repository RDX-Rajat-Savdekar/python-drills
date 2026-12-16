# id: gen-32
# title: Bare raise re-raises
# section: 24-iter-gen-ctx
# tags: raise, re-raise, except
# gotcha: A bare `raise` inside except re-raises the same exception after you log or clean up.
# why: log-and-rethrow, partial rollback
try:
    try:
        int("x")
    except ValueError:
        print("log it")
        raise
except ValueError as e:
    print("outer got", e)
# expect:
# log it
# outer got invalid literal for int() with base 10: 'x'
