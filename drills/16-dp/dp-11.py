# id: dp-11
# title: String dp with +1 padding
# section: 16-dp
# tags: strings, 2-D, padding, LCS
# gotcha: Table is (len(a)+1) x (len(b)+1); cell [i][j] uses a[i-1], b[j-1] because row/col 0 means empty prefix.
# why: Longest Common Subsequence, Edit Distance, Interleaving String
a, b = "abc", "ac"
dp = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
for i in range(1, len(a) + 1):
    for j in range(1, len(b) + 1):
        if a[i - 1] == b[j - 1]:
            dp[i][j] = dp[i - 1][j - 1] + 1
        else:
            dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
print(dp[-1][-1])
# expect:
# 2
