# id: gen-13
# title: Infinite generator with islice
# section: 24-iter-gen-ctx
# tags: generator, infinite, islice
# gotcha: An infinite generator is fine if you only take what you need; islice slices an iterator.
# why: id generators, fibonacci stream, take-first-n
from itertools import islice

def naturals():
    n = 0
    while True:
        yield n
        n += 1

print(list(islice(naturals(), 5)))
print(list(islice(naturals(), 2, 4)))
# expect:
# [0, 1, 2, 3, 4]
# [2, 3]
