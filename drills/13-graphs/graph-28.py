# id: graph-28
# title: Deep recursion limit
# section: 13-graphs
# tags: recursion limit, RecursionError, setrecursionlimit
# gotcha: Python caps recursion near 1000 frames. A long chain graph needs setrecursionlimit or iterative DFS.
# why: number of islands on big grids, longest increasing path
# level: extra
import sys
def depth(n):
    return 0 if n == 0 else 1 + depth(n - 1)
try:
    depth(5000)
except RecursionError:
    print("RecursionError")
sys.setrecursionlimit(10000)
print(depth(5000))
# expect:
# RecursionError
# 5000
