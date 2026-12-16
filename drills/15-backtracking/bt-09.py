# id: bt-09
# title: Pruning stops dead branches early
# section: 15-backtracking
# tags: pruning, break, sorted candidates
# gotcha: Sort first, then break (not continue) once a candidate is too big: all later ones are bigger.
# why: combination sum, combination sum II
cand, target, path, res, calls = [1, 2, 8, 9], 3, [], [], 0
def go(start, left):
    global calls
    calls += 1
    if left == 0:
        res.append(path[:])
        return
    for i in range(start, len(cand)):
        if cand[i] > left:
            break
        path.append(cand[i])
        go(i + 1, left - cand[i])
        path.pop()
go(0, target)
print(res, calls)
# expect:
# [[1, 2]] 4
