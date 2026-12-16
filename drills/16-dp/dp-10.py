# id: dp-10
# title: Bottom-up from the end
# section: 16-dp
# tags: bottom-up, reverse range
# gotcha: When dp[i] depends on LATER indices, loop i from n-1 down to 0: range(n - 1, -1, -1).
# why: Word Break, Jump Game, Decode Ways
nums = [2, 3, 1, 1, 4]
n = len(nums)
dp = [False] * n
dp[n - 1] = True
for i in range(n - 2, -1, -1):
    dp[i] = any(dp[j] for j in range(i + 1, min(n, i + nums[i] + 1)))
print(dp)
# expect:
# [True, True, True, True, True]
