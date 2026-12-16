# id: list-30
# title: Negative indices and slices
# section: 03-lists
# tags: list, index, slice, negative
# gotcha: a[-1] is the last item; a[-k:] is the last k items; a[:-1] drops the last one.
# why: rotate array, remove nth node, kth largest, valid palindrome
a = [10, 20, 30, 40]
print(a[-1], a[-2], a[-3:], a[:-1])
print(a[len(a) - 1], a[1:-1])
print(a[10:], a[-10:2])
# expect:
# 40 30 [20, 30, 40] [10, 20, 30]
# 40 [20, 30]
# [] [10, 20]
