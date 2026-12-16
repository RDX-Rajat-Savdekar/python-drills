# id: list-29
# title: min, max, sum and len
# section: 03-lists
# tags: list, min, max, sum, len
# gotcha: min and max of an empty list raise ValueError; give default=... or guard against emptiness.
# why: best time to buy and sell stock, maximum subarray, maximum depth
a = [4, -1, 7]
print(min(a), max(a), sum(a), len(a))
print(max([], default=0))
try:
    max([])
except ValueError as e:
    print("ValueError", e)
# expect:
# -1 7 10 3
# 0
# ValueError max() iterable argument is empty
