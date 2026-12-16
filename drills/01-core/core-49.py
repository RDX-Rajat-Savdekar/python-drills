# id: core-49
# title: Slices copy, not view
# section: 01-core
# tags: slice, copy, view
# gotcha: A slice builds a new list each time (O(k)), so editing the slice never edits the original.
# why: Binary Search recursion, Merge Sort, Quick Sort
a = [1, 2, 3, 4]
part = a[1:3]
part[0] = 99
print(a)
print(part)
print(a[:] is a, a[:] == a)
# expect:
# [1, 2, 3, 4]
# [99, 3]
# False True
