# id: list-16
# title: Append a copy in backtracking
# section: 03-lists
# tags: list, append, copy, backtracking
# gotcha: res.append(path) stores a reference; later mutation changes it. Append path[:] or list(path).
# why: subsets, permutations, combination sum, palindrome partitioning
path, wrong, right = [], [], []
for x in [1, 2]:
    path.append(x)
    wrong.append(path)
    right.append(path[:])
print(wrong)
print(right)
# expect:
# [[1, 2], [1, 2]]
# [[1], [1, 2]]
