# id: itl-18
# title: Skeleton: subsets by combinations
# section: 18-itertools
# tags: skeleton, combinations, chain
# gotcha: All subsets are combinations of every size 0..n chained together.
# why: Subsets, Combinations
from itertools import chain, combinations
nums = [1, 2, 3]
subs = chain.from_iterable(combinations(nums, r) for r in range(len(nums) + 1))
print([list(s) for s in subs])
# expect:
# [[], [1], [2], [3], [1, 2], [1, 3], [2, 3], [1, 2, 3]]
