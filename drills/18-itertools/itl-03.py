# id: itl-03
# title: product: nested loops flattened
# section: 18-itertools
# tags: product, cartesian
# gotcha: product(a, b) yields tuples, with the LAST iterable changing fastest.
# why: Letter Combinations of a Phone Number, Generate Parentheses
from itertools import product
pairs = list(product("ab", [1, 2]))
print(pairs)
print(len(pairs))
# expect:
# [('a', 1), ('a', 2), ('b', 1), ('b', 2)]
# 4
