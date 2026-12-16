# id: dp-12
# title: 0/1 knapsack: capacity backwards
# section: 16-dp
# tags: knapsack, 0/1, 1-D
# gotcha: Loop capacity from high to low so each item is used at most once.
# why: Partition Equal Subset Sum, Target Sum, Last Stone Weight II
items, cap = [3, 4], 7
dp = [0] * (cap + 1)
dp[0] = 1
for x in items:
    for c in range(cap, x - 1, -1):
        dp[c] += dp[c - x]
print(dp)
# expect:
# [1, 0, 0, 1, 1, 0, 0, 1]
