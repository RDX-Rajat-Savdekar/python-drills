# id: intv-10
# title: Mixed types cannot be sorted
# section: 14-intervals-sorting
# tags: TypeError, mixed types, comparison
# gotcha: Python 3 refuses to compare int with str or None. Convert first or use a key.
# why: sorting parsed input, merging mixed data
try:
    sorted([2, "1"])
except TypeError:
    print("TypeError")
print(sorted(["2", "1"]))
# expect:
# TypeError
# ['1', '2']
