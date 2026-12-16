# id: bt-20
# title: Build N-Queens board rows
# section: 15-backtracking
# tags: string rows, join, queens list
# gotcha: Track queen columns in a list indexed by row, then build each row string with '.' * c + 'Q'.
# why: n-queens
# level: extra
n, queens = 4, [1, 3, 0, 2]
board = ["." * c + "Q" + "." * (n - c - 1) for c in queens]
print(board)
# expect:
# ['.Q..', '...Q', 'Q...', '..Q.']
