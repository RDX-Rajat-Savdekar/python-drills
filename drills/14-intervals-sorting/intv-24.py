# id: intv-24
# title: Sort a copy, keep the original
# section: 14-intervals-sorting
# tags: sorted, copy, original order
# gotcha: Sort a copy when you still need original indexes. Pair each value with its index first.
# why: two sum II variants, car fleet, queue reconstruction
pos = [5, 1, 3]
order = sorted(range(len(pos)), key=lambda i: pos[i])
print(order)
print(sorted((v, i) for i, v in enumerate(pos)))
# expect:
# [1, 2, 0]
# [(1, 1), (3, 2), (5, 0)]
