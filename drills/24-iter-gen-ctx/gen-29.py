# id: gen-29
# title: Built-in hierarchy: LookupError
# section: 24-iter-gen-ctx
# tags: exception hierarchy, LookupError, KeyError, IndexError
# gotcha: KeyError and IndexError both inherit LookupError; ZeroDivisionError inherits ArithmeticError.
# why: catching either missing key or bad index
print(issubclass(KeyError, LookupError), issubclass(IndexError, LookupError))
print(issubclass(ZeroDivisionError, ArithmeticError))
try:
    [1][5]
except LookupError as e:
    print("lookup", type(e).__name__)
# expect:
# True True
# True
# lookup IndexError
