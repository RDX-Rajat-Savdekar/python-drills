# id: bt-19
# title: N-Queens with three sets
# section: 15-backtracking
# tags: sets, diagonals, r + c, r - c, n-queens
# gotcha: One diagonal direction shares r + c, the other shares r - c. Keep a set for each, plus columns.
# why: n-queens, n-queens II
n, cols, d1, d2, count = 4, set(), set(), set(), 0
def go(r):
    global count
    if r == n:
        count += 1
        return
    for c in range(n):
        if c in cols or r + c in d1 or r - c in d2:
            continue
        cols.add(c); d1.add(r + c); d2.add(r - c)
        go(r + 1)
        cols.remove(c); d1.remove(r + c); d2.remove(r - c)
go(0)
print(count)
# expect:
# 2
