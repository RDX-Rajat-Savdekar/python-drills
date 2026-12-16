# id: itl-12
# title: islice: slice an iterator
# section: 18-itertools
# tags: islice, lazy
# gotcha: Iterators can't use [a:b]; islice(it, a, b) works but it CONSUMES elements as it skips.
# why: Top K from a stream, Design generators/iterators
from itertools import islice
it = iter(range(10))
print(list(islice(it, 3)))
print(list(islice(it, 2, 4)))
# expect:
# [0, 1, 2]
# [5, 6]
