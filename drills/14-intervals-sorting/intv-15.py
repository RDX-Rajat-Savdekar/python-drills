# id: intv-15
# title: Overlap test between two intervals
# section: 14-intervals-sorting
# tags: overlap, intervals, comparison
# gotcha: Sorted by start, a overlaps b when a's end >= b's start. Use > if touching must not count.
# why: merge intervals, meeting rooms, non-overlapping intervals
a = [1, 3]
b = [3, 5]
c = [4, 6]
print(a[1] >= b[0], a[1] >= c[0])
print(a[1] > b[0])
# expect:
# True False
# False
