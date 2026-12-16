# id: list-13
# title: Slice delete and slice assign
# section: 03-lists
# tags: list, del, slice, assign
# gotcha: Slices can be deleted or assigned: del a[1:3] removes a range; a[:] = x replaces contents in place.
# why: remove duplicates, rotate array, merge sorted array
a = [0, 1, 2, 3, 4]
del a[1:3]
print(a)
a[:2] = [9]
print(a)
a[:] = [7, 7]
print(a)
# expect:
# [0, 3, 4]
# [9, 4]
# [7, 7]
