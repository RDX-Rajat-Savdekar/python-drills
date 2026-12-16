# id: gen-27
# title: Catch order: specific before general
# section: 24-iter-gen-ctx
# tags: except, exception hierarchy, order
# gotcha: The first matching except wins, so list subclasses before their parents.
# why: multi-except in service/LLD code
class AppError(Exception): pass
class NotFound(AppError): pass

try:
    raise NotFound("x")
except NotFound:
    print("NotFound")
except AppError:
    print("AppError")
# expect:
# NotFound
