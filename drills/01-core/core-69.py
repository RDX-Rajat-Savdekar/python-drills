# id: core-69
# title: lambda and sort keys
# section: 01-core
# tags: lambda, sorted, key
# gotcha: A lambda is a one-expression function; key=lambda picks what to sort by, and a tuple key breaks ties.
# why: Merge Intervals, K Closest Points, Top K Frequent, Reconstruct Itinerary
pts = [(2, 1), (1, 5), (1, 2)]
print(sorted(pts, key=lambda p: p[1]))
print(sorted(pts, key=lambda p: (p[0], -p[1])))
print(sorted(["bb", "a", "cc"], key=len))
# expect:
# [(2, 1), (1, 2), (1, 5)]
# [(1, 5), (1, 2), (2, 1)]
# ['a', 'bb', 'cc']
