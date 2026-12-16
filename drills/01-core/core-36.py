# id: core-36
# title: range stops before stop
# section: 01-core
# tags: range, stop, exclusive
# gotcha: range(a, b) includes a but excludes b, and range(n) is 0..n-1; wrap in list() to see it.
# why: Almost every loop; Climbing Stairs, Pascal's Triangle
print(list(range(5)))
print(list(range(2, 5)))
print(list(range(0, 10, 3)))
print(list(range(0)), len(range(2, 10, 3)))
# expect:
# [0, 1, 2, 3, 4]
# [2, 3, 4]
# [0, 3, 6, 9]
# [] 3
