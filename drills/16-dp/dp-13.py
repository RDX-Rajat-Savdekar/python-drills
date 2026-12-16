# id: dp-13
# title: Unbounded knapsack: forwards
# section: 16-dp
# tags: knapsack, unbounded, coin change II
# gotcha: Looping capacity upward lets the same coin be reused; downward would forbid it.
# why: Coin Change, Coin Change II, Perfect Squares
coins, amount = [1, 2], 4
dp = [0] * (amount + 1)
dp[0] = 1
for c in coins:
    for a in range(c, amount + 1):
        dp[a] += dp[a - c]
print(dp)
# expect:
# [1, 1, 2, 2, 3]
