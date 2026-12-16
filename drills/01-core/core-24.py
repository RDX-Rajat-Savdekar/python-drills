# id: core-24
# title: float('inf') as a sentinel
# section: 01-core
# tags: inf, float, sentinel
# gotcha: float('inf') compares greater than every number, so it is a safe starting value for a running min.
# why: Best Time to Buy and Sell Stock, Min Cost Climbing Stairs, Dijkstra
best = float("inf")
for x in [5, 3, 8]:
    best = min(best, x)
print(best)
print(float("inf") > 10 ** 100, -float("inf") < -10 ** 100)
print(float("inf") + 1, float("inf") == float("inf"))
# expect:
# 3
# True True
# inf True
