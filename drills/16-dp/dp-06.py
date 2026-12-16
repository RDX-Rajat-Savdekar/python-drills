# id: dp-06
# title: 1-D table sized n + 1
# section: 16-dp
# tags: table, bottom-up, 1-D
# gotcha: Size n + 1 so index n exists; dp[i] means the answer for the first i items.
# why: Climbing Stairs, Min Cost Climbing Stairs, Decode Ways
n = 5
dp = [0] * (n + 1)
dp[0] = dp[1] = 1
for i in range(2, n + 1):
    dp[i] = dp[i - 1] + dp[i - 2]
print(dp)
# expect:
# [1, 1, 2, 3, 5, 8]
