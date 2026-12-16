# id: bt-11
# title: Wrong dedupe check i > 0
# section: 15-backtracking
# tags: duplicates, off-by-one, i > 0 trap
# gotcha: Using i > 0 also skips a repeated value deeper in the path, and loses [2, 2].
# why: subsets II, combination sum II
nums, path, res = [2, 2], [], []
def go(start):
    res.append(path[:])
    for i in range(start, len(nums)):
        if i > 0 and nums[i] == nums[i - 1]:
            continue
        path.append(nums[i])
        go(i + 1)
        path.pop()
go(0)
print(res, "missing [2, 2]")
# expect:
# [[], [2]] missing [2, 2]
