# id: gen-08
# title: map, zip, filter are one-shot iterators
# section: 24-iter-gen-ctx
# tags: map, zip, filter, iterator, exhausted
# gotcha: In Python 3 map, zip and filter return iterators: print or reuse them and they're gone.
# why: Python 2 habits, len(map(...)) errors
m = map(str, [1, 2])
print(list(m), list(m))
z = zip("ab", [1, 2])
print(len(list(z)), len(list(z)))
try:
    len(map(str, [1]))
except TypeError as e:
    print("TypeError", e)
# expect:
# ['1', '2'] []
# 2 0
# TypeError object of type 'map' has no len()
