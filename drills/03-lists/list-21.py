# id: list-21
# title: Sorting rows by a column
# section: 03-lists
# tags: list, sort, key, lambda, intervals
# gotcha: Sort rows with key=lambda row: row[i]; by default rows compare element by element from the left.
# why: merge intervals, insert interval, non-overlapping intervals, meeting rooms
iv = [[3, 4], [1, 9], [1, 2]]
print(sorted(iv))
print(sorted(iv, key=lambda x: x[1]))
print(sorted(iv, key=lambda x: (x[0], -x[1])))
# expect:
# [[1, 2], [1, 9], [3, 4]]
# [[1, 2], [3, 4], [1, 9]]
# [[1, 9], [1, 2], [3, 4]]
