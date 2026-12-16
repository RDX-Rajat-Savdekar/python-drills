# id: dp-16
# title: Tuple keys for memo
# section: 16-dp
# tags: memo, tuple key, grid
# gotcha: Use a tuple (i, j) as the dict key; a list key raises TypeError and a string key is slow.
# why: Unique Paths, Minimum Path Sum, Longest Increasing Path in a Matrix
memo = {}
def paths(r, c):
    if r == 0 or c == 0:
        return 1
    if (r, c) not in memo:
        memo[(r, c)] = paths(r - 1, c) + paths(r, c - 1)
    return memo[(r, c)]
print(paths(2, 2), sorted(memo))
# expect:
# 6 [(1, 1), (1, 2), (2, 1), (2, 2)]
