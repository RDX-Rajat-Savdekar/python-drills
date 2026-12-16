# id: core-72
# title: Recursion depth limit
# section: 01-core
# tags: recursion, RecursionError, sys
# gotcha: Recursion depth is capped near 1000, then RecursionError; very deep DFS needs a loop.
# why: DFS on a long linked list, Climbing Stairs memo, Flood Fill
import sys
sys.setrecursionlimit(200)
print(sys.getrecursionlimit())
def down(n):
    return down(n + 1)
try:
    down(0)
except RecursionError:
    print("RecursionError")
# expect:
# 200
# RecursionError
