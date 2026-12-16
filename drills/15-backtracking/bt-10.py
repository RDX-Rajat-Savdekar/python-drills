# id: bt-10
# title: Skip duplicates after sorting
# section: 15-backtracking
# tags: duplicates, sort, i > start
# gotcha: Sort, then skip nums[i] equal to nums[i-1] only when i > start. That means same level, not same path.
# why: subsets II, combination sum II, permutations II
nums, path, res = sorted([2, 1, 2]), [], []
def go(start):
    res.append(path[:])
    for i in range(start, len(nums)):
        if i > start and nums[i] == nums[i - 1]:
            continue
        path.append(nums[i])
        go(i + 1)
        path.pop()
go(0)
print(res)
# expect:
# [[], [1], [1, 2], [1, 2, 2], [2], [2, 2]]
