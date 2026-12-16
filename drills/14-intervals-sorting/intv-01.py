# id: intv-01
# title: Sort by start with a key
# section: 14-intervals-sorting
# tags: sort, key, lambda, intervals
# gotcha: key= takes a function of ONE item. sort() sorts in place and returns None.
# why: merge intervals, insert interval, meeting rooms
iv = [[3, 4], [1, 2], [2, 5]]
iv.sort(key=lambda x: x[0])
print(iv)
# expect:
# [[1, 2], [2, 5], [3, 4]]
