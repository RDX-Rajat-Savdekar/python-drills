# id: itl-05
# title: permutations
# section: 18-itertools
# tags: permutations, order matters
# gotcha: Order matters and positions are treated as distinct, so duplicates in the input give duplicate outputs.
# why: Permutations, Permutations II, Next Permutation
from itertools import permutations
print(list(permutations([1, 2, 3], 2)))
print(len(set(permutations([1, 1, 2]))), len(list(permutations([1, 1, 2]))))
# expect:
# [(1, 2), (1, 3), (2, 1), (2, 3), (3, 1), (3, 2)]
# 3 6
