# id: bt-07
# title: Combinations with a start index
# section: 15-backtracking
# tags: combinations, start index, i + 1
# gotcha: Recurse with i + 1 so each combination is built in increasing order and never repeats.
# why: combinations, combination sum II
n, k, path, res = 4, 2, [], []
def go(start):
    if len(path) == k:
        res.append(path[:])
        return
    for i in range(start, n + 1):
        path.append(i)
        go(i + 1)
        path.pop()
go(1)
print(res)
# expect:
# [[1, 2], [1, 3], [1, 4], [2, 3], [2, 4], [3, 4]]
