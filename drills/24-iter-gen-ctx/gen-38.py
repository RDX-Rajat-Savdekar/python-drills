# id: gen-38
# title: assert and AssertionError
# section: 24-iter-gen-ctx
# tags: assert, AssertionError
# gotcha: assert cond, msg raises AssertionError when cond is falsy; don't use it for input validation.
# why: invariants in LLD, test-style checks
try:
    assert 1 + 1 == 3, "math broke"
except AssertionError as e:
    print("AssertionError", e)
assert 2 > 1
print("fine")
# expect:
# AssertionError math broke
# fine
