# id: gen-07
# title: Generator is exhausted after one pass
# section: 24-iter-gen-ctx
# tags: generator, exhausted
# gotcha: Looping over a generator a second time yields nothing; call the function again for a fresh one.
# why: reusing a generator or map object by mistake
g = (x * x for x in range(3))
print(list(g))
print(list(g))
print(sum(x * x for x in range(3)))
# expect:
# [0, 1, 4]
# []
# 5
