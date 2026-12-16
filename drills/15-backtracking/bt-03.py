# id: bt-03
# title: Subsets by include or skip
# section: 15-backtracking
# tags: subsets, two branches, recursion
# gotcha: At each index branch twice: include nums[i], then skip it. Copy path at the leaves.
# why: subsets
nums, path, res = [1, 2], [], []
def go(i):
    if i == len(nums):
        res.append(path[:])
        return
    path.append(nums[i])
    go(i + 1)
    path.pop()
    go(i + 1)
go(0)
print(res)
# expect:
# [[1, 2], [1], [2], []]
