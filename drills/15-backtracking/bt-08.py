# id: bt-08
# title: Reuse allowed: recurse with i
# section: 15-backtracking
# tags: combination sum, reuse, start index
# gotcha: If an item may be reused, recurse with i, not i + 1. Using i + 1 forbids reuse.
# why: combination sum
cand, target, path, res = [2, 3], 5, [], []
def go(start, left):
    if left == 0:
        res.append(path[:])
        return
    for i in range(start, len(cand)):
        if cand[i] <= left:
            path.append(cand[i])
            go(i, left - cand[i])
            path.pop()
go(0, target)
print(res)
# expect:
# [[2, 3]]
