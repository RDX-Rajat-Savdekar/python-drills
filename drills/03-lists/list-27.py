# id: list-27
# title: reverse in place vs reversed copy
# section: 03-lists
# tags: list, reverse, reversed, slice
# gotcha: a.reverse() mutates and returns None; a[::-1] makes a new list; reversed(a) is a one-shot iterator.
# why: reverse string, rotate array, reverse linked list, rotate image
a = [1, 2, 3]
print(a[::-1], a)
print(list(reversed(a)), a)
r = a.reverse()
print(a, r)
# expect:
# [3, 2, 1] [1, 2, 3]
# [3, 2, 1] [1, 2, 3]
# [3, 2, 1] None
