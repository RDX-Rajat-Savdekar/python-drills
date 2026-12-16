# id: bt-02
# title: Appending path stores a reference
# section: 15-backtracking
# tags: list aliasing, path[:], result
# gotcha: result.append(path) stores the SAME list that later changes. Append a copy: path[:] or list(path).
# why: subsets, permutations, combination sum
path, bad, good = [], [], []
for x in (1, 2):
    path.append(x)
    bad.append(path)
    good.append(path[:])
print(bad)
print(good)
# expect:
# [[1, 2], [1, 2]]
# [[1], [1, 2]]
