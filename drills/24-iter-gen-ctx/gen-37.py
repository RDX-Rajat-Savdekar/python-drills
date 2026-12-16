# id: gen-37
# title: else clause skips on exception
# section: 24-iter-gen-ctx
# tags: try, else, except
# gotcha: Put code that must run only on success in else, so its own errors aren't caught by the except.
# why: parsing then using, retry loops
try:
    n = int("12")
except ValueError:
    print("bad")
else:
    print("ok", n + 1)
# expect:
# ok 13
