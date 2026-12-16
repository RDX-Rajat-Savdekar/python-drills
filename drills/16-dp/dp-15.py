# id: dp-15
# title: return dp[-1]
# section: 16-dp
# tags: negative index, last cell
# gotcha: dp[-1] is the last cell, so it is the answer only when the table is sized exactly to the target.
# why: Climbing Stairs, House Robber, Coin Change
dp = [0] * 4
dp[0], dp[1] = 1, 1
for i in range(2, 4):
    dp[i] = dp[i - 1] + dp[i - 2]
print(dp[-1], dp[3] == dp[-1])
# expect:
# 3 True
