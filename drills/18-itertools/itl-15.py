# id: itl-15
# title: functools.reduce
# section: 18-itertools
# tags: functools, reduce, fold
# gotcha: reduce(f, xs, init) folds left to a single value; give an initial value so empty lists don't raise TypeError.
# why: Single Number, Multiply Strings, Evaluate expressions
from functools import reduce
from operator import xor, mul
print(reduce(xor, [4, 1, 2, 1, 2]))
print(reduce(mul, [1, 2, 3, 4], 1))
try:
    reduce(mul, [])
except TypeError as e:
    print("TypeError")
# expect:
# 4
# 24
# TypeError
