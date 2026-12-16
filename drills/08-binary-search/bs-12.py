# id: bs-12
# title: bisect with key=
# section: 08-binary-search
# tags: bisect, key function, Python 3.10
# gotcha: key= maps each list item, but the searched value is already a key. It is not mapped.
# why: time based key-value store, car fleet, search by record field
from bisect import bisect_left
people = [("a", 20), ("b", 30), ("c", 40)]
i = bisect_left(people, 30, key=lambda p: p[1])
print(i, people[i])
# expect:
# 1 ('b', 30)
