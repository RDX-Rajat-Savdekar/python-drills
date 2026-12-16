# id: list-33
# title: Removing while looping
# section: 03-lists
# tags: list, mutate, iterate, trap
# gotcha: Removing from a list while looping over it skips items; iterate over a copy or build a new list.
# why: remove element, remove duplicates, move zeroes
# level: extra
a = [1, 1, 2, 3]
for x in a:
    if x == 1:
        a.remove(x)
print(a)
b = [1, 1, 2, 3]
b = [x for x in b if x != 1]
print(b)
# expect:
# [1, 2, 3]
# [2, 3]
