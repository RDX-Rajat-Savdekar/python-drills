# id: dp-08
# title: float('inf') init plus min
# section: 16-dp
# tags: inf, min, coin change
# gotcha: Initialise "impossible" as float('inf'), then test dp[amount] == inf at the end, not just > amount.
# why: Coin Change, Perfect Squares, Min Cost Climbing Stairs
coins, amount = [2], 3
dp = [0] + [float('inf')] * amount
for a in range(1, amount + 1):
    for c in coins:
        if a - c >= 0:
            dp[a] = min(dp[a], dp[a - c] + 1)
print(dp)
print(dp[amount] if dp[amount] != float('inf') else -1)
# expect:
# [0, inf, 1, inf]
# -1
