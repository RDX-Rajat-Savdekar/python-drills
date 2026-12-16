# id: bt-16
# title: Collecting into a result list
# section: 15-backtracking
# tags: result list, closure, nonlocal
# gotcha: A nested function can append to an outer list freely. Rebinding an outer number needs nonlocal.
# why: subsets, combination sum, n-queens
def solve():
    res, total = [], 0
    def go(x):
        nonlocal total
        res.append(x)
        total += 1
    go(5)
    return res, total
print(solve())
# expect:
# ([5], 1)
