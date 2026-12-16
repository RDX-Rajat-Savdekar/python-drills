# id: gen-02
# title: StopIteration at the end
# section: 24-iter-gen-ctx
# tags: next, StopIteration, default
# gotcha: next() past the end raises StopIteration; next(it, default) returns the default instead.
# why: first match: next((x for x in xs if ok(x)), None)
it = iter([1])
next(it)
try:
    next(it)
except StopIteration:
    print("StopIteration")
print(next(it, "done"))
# expect:
# StopIteration
# done
