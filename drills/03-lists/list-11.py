# id: list-11
# title: index finds the first match
# section: 03-lists
# tags: list, index, ValueError
# gotcha: list.index returns the FIRST position and raises ValueError when the value is missing.
# why: two sum, find first and last position, search insert position
a = [5, 7, 5]
print(a.index(5), a.index(5, 1))
try:
    a.index(9)
except ValueError:
    print("ValueError")
# expect:
# 0 2
# ValueError
