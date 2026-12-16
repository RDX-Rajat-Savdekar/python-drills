# id: list-32
# title: Swap with tuple assignment
# section: 03-lists
# tags: list, swap, unpack, tuple
# gotcha: a[i], a[j] = a[j], a[i] swaps without a temp; the right side is evaluated fully first.
# why: reverse string, sort colors, next permutation, move zeroes
a = [1, 2, 3]
a[0], a[2] = a[2], a[0]
print(a)
x, y = 1, 2
x, y = y, x + y
print(x, y)
# expect:
# [3, 2, 1]
# 2 3
