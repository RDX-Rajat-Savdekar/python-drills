# id: intv-03
# title: Default order of tuples and lists
# section: 14-intervals-sorting
# tags: tuple ordering, lexicographic, default sort
# gotcha: Without a key, lists and tuples sort by first item, then second on ties, and so on.
# why: merge intervals, k closest points
iv = [[2, 3], [1, 9], [1, 2]]
print(sorted(iv))
print(sorted([(2, "b"), (1, "z"), (2, "a")]))
# expect:
# [[1, 2], [1, 9], [2, 3]]
# [(1, 'z'), (2, 'a'), (2, 'b')]
