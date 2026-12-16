# id: list-04
# title: Make a list of n zeros
# section: 03-lists
# tags: list, repeat, init
# gotcha: [0] * n makes n independent ints, which is safe because ints are immutable.
# why: prefix sums, climbing stairs, house robber
n = 4
dp = [0] * n
dp[1] = 5
print(dp)
print([None] * 3, [False] * 3)
print([1, 2] * 2)
# expect:
# [0, 5, 0, 0]
# [None, None, None] [False, False, False]
# [1, 2, 1, 2]
