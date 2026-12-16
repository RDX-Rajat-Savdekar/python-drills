# id: bs-13
# title: insort with key= maps x too
# section: 08-binary-search
# tags: insort, key function
# gotcha: Unlike bisect, insort applies key to the inserted item itself. Pass the whole record.
# why: my calendar, stock price fluctuation
# level: extra
from bisect import insort
people = [("a", 20), ("c", 40)]
insort(people, ("b", 30), key=lambda p: p[1])
print(people)
# expect:
# [('a', 20), ('b', 30), ('c', 40)]
