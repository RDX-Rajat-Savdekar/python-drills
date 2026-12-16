# id: gen-01
# title: iter() and next()
# section: 24-iter-gen-ctx
# tags: iter, next, iterator
# gotcha: iter(x) gives an iterator; each next() advances it and it never goes backwards.
# why: manual traversal, peeking the first item
it = iter([10, 20])
print(next(it))
print(next(it))
print(list(it))
# expect:
# 10
# 20
# []
