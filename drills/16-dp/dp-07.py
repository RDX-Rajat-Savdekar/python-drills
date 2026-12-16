# id: dp-07
# title: 2-D table: comprehension, not *
# section: 16-dp
# tags: 2-D, aliasing, comprehension
# gotcha: [[0] * n] * m repeats ONE row m times; write one cell and every row changes.
# why: Unique Paths, Longest Common Subsequence, Edit Distance
bad = [[0] * 3] * 2
bad[0][0] = 9
good = [[0] * 3 for _ in range(2)]
good[0][0] = 9
print(bad)
print(good)
# expect:
# [[9, 0, 0], [9, 0, 0]]
# [[9, 0, 0], [0, 0, 0]]
