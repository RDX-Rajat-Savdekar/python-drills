# id: core-01
# title: Assignment binds a name
# section: 01-core
# tags: names, alias, list
# gotcha: b = a copies nothing: both names point at the same list, so mutating through one shows through the other.
# why: Merge Intervals, Subsets, any in-place list update
a = [1, 2]
b = a
b.append(3)
print(a)
print(b)
# expect:
# [1, 2, 3]
# [1, 2, 3]
