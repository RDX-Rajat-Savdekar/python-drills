# id: core-35
# title: Unpack inside a for loop
# section: 01-core
# tags: unpack, for, enumerate, nested
# gotcha: Wrap the pair in parentheses when enumerating pairs: for i, (a, b) in enumerate(pairs).
# why: Merge Intervals, Insert Interval, Meeting Rooms
pairs = [(1, 3), (2, 6)]
for a, b in pairs:
    print(a, b)
for i, (a, b) in enumerate(pairs):
    print(i, a, b)
# expect:
# 1 3
# 2 6
# 0 1 3
# 1 2 6
