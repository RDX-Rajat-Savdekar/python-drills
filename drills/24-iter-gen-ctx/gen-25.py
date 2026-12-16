# id: gen-25
# title: Custom exception class
# section: 24-iter-gen-ctx
# tags: custom exception, Exception, inheritance
# gotcha: Subclass Exception (not BaseException) to make domain errors; the message is stored in args.
# why: InsufficientFunds, OutOfStock, InvalidMove
class InsufficientFunds(Exception):
    pass

try:
    raise InsufficientFunds("need 50 more")
except InsufficientFunds as e:
    print(type(e).__name__, e, e.args)
# expect:
# InsufficientFunds need 50 more ('need 50 more',)
