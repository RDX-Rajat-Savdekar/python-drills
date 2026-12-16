# id: graph-07
# title: Bounds check before indexing
# section: 13-graphs
# tags: bounds check, negative index, IndexError
# gotcha: Check bounds BEFORE indexing. Index -1 does not fail: it silently wraps to the last item.
# why: number of islands, max area of island
grid = [[1, 2], [3, 4]]
print(grid[-1][-1])
r, c = -1, 0
print(0 <= r < 2 and grid[r][c])
try:
    print(grid[2][0])
except IndexError as e:
    print("IndexError", e)
# expect:
# 4
# False
# IndexError list index out of range
