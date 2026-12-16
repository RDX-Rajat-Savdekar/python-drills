# id: gen-39
# title: next() on an empty iterator
# section: 24-iter-gen-ctx
# tags: next, StopIteration, while
# gotcha: Calling next() on an empty iterator inside code that isn't a for loop raises StopIteration.
# why: peek/hasNext iterators
it = iter([])
try:
    first = next(it)
except StopIteration:
    first = None
print(first)
# expect:
# None
