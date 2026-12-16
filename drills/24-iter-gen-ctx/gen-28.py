# id: gen-28
# title: General except first hides the specific
# section: 24-iter-gen-ctx
# tags: except, hierarchy, shadowing
# gotcha: An except for the parent placed first catches the subclass too, so the later clause never runs.
# why: dead except branches
class AppError(Exception): pass
class NotFound(AppError): pass

try:
    raise NotFound("x")
except AppError:
    print("AppError got it")
except NotFound:
    print("never reached")
# expect:
# AppError got it
