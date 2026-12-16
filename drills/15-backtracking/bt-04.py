# id: bt-04
# title: Subsets with a start index
# section: 15-backtracking
# tags: start index, subsets, for loop
# gotcha: Loop from start and recurse with i + 1, so choices only move forward. Record path at every call.
# why: subsets, combinations
nums, path, res = [1, 2, 3], [], []
def go(start):
    res.append(path[:])
    for i in range(start, len(nums)):
        path.append(nums[i])
        go(i + 1)
        path.pop()
go(0)
print(res)
# expect:
# [[], [1], [1, 2], [1, 2, 3], [1, 3], [2], [2, 3], [3]]
