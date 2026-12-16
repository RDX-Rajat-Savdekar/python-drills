# id: itl-11
# title: chain and chain.from_iterable
# section: 18-itertools
# tags: chain, flatten
# gotcha: chain glues iterables lazily; flatten a list of lists with chain.from_iterable(rows).
# why: Flatten Nested List Iterator, Merge k Sorted Lists, Spiral Matrix
from itertools import chain
print(list(chain([1, 2], (3,), "ab")))
rows = [[1, 2], [3], [4, 5]]
print(list(chain.from_iterable(rows)))
# expect:
# [1, 2, 3, 'a', 'b']
# [1, 2, 3, 4, 5]
