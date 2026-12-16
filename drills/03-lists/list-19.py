# id: list-19
# title: sort in place vs sorted
# section: 03-lists
# tags: list, sort, sorted, None
# gotcha: a.sort() sorts in place and returns None; sorted(a) returns a new list.
# why: merge intervals, 3sum, meeting rooms, car fleet
a = [3, 1, 2]
b = sorted(a)
print(a, b)
r = a.sort()
print(a, r)
a.sort(reverse=True)
print(a)
# expect:
# [3, 1, 2] [1, 2, 3]
# [1, 2, 3] None
# [3, 2, 1]
