# id: list-12
# title: remove, del and clear
# section: 03-lists
# tags: list, remove, del, clear
# gotcha: remove(x) deletes the first VALUE x; del a[i] deletes by position; clear() empties in place.
# why: remove element, remove duplicates, move zeroes
a = [1, 2, 1, 3]
a.remove(1)
print(a)
del a[0]
print(a)
a.clear()
print(a)
try:
    [1].remove(9)
except ValueError as e:
    print("ValueError", e)
# expect:
# [2, 1, 3]
# [1, 3]
# []
# ValueError list.remove(x): x not in list
