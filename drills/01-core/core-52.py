# id: core-52
# title: min and max default
# section: 01-core
# tags: min, max, default, empty
# gotcha: max([]) raises ValueError; pass default= to get a fallback for an empty input.
# why: Maximum Subarray, Longest Consecutive Sequence, Largest Rectangle
print(max([], default=0))
print(min([], default=None))
try:
    max([])
except ValueError:
    print("ValueError")
print(max([2, 9, 4], default=0))
# expect:
# 0
# None
# ValueError
# 9
