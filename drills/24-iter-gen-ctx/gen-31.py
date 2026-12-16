# id: gen-31
# title: except Exception as e
# section: 24-iter-gen-ctx
# tags: except, as e, str(e), repr(e)
# gotcha: e is only defined inside the except block; str(e) gives the message, repr(e) the class too.
# why: logging errors, printing failure reasons
try:
    {}["id"]
except Exception as e:
    print(str(e), repr(e), type(e).__name__)
# expect:
# 'id' KeyError('id') KeyError
