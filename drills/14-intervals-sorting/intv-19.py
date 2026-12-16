# id: intv-19
# title: Meeting rooms I with sorted starts
# section: 14-intervals-sorting
# tags: sort, adjacent compare, any
# gotcha: After sorting by start, only neighbours can clash. Compare each start with the previous end.
# why: meeting rooms
m = sorted([[7, 10], [2, 4], [4, 6]])
clash = any(m[i][0] < m[i - 1][1] for i in range(1, len(m)))
print(clash)
# expect:
# False
