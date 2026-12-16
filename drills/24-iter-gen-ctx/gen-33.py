# id: gen-33
# title: raise ... from chains errors
# section: 24-iter-gen-ctx
# tags: raise from, __cause__, exception chaining
# gotcha: raise New from old wraps a low-level error in a domain error and records the cause.
# why: wrapping KeyError into NotFound
class NotFound(Exception): pass

try:
    try:
        {}["k"]
    except KeyError as e:
        raise NotFound("no k") from e
except NotFound as e:
    print(e, "<-", repr(e.__cause__))
# expect:
# no k <- KeyError('k')
