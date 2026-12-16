# id: itl-04
# title: product with repeat=
# section: 18-itertools
# tags: product, repeat
# gotcha: product(x, repeat=n) is n nested loops over the same iterable (with repeats allowed).
# why: Generate Parentheses, Letter Combinations, Subsets (binary choices)
from itertools import product
print(list(product("01", repeat=2)))
print(len(list(product(range(3), repeat=3))))
# expect:
# [('0', '0'), ('0', '1'), ('1', '0'), ('1', '1')]
# 27
