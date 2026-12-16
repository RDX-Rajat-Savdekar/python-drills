# id: bt-06
# title: Permutations by swapping
# section: 15-backtracking
# tags: swap, in place permutations, tuple swap
# gotcha: Swap index i with j, recurse, then swap back. No used set needed. Copy at the leaf.
# why: permutations
# level: extra
nums, res = [1, 2, 3], []
def go(i):
    if i == len(nums):
        res.append(nums[:])
        return
    for j in range(i, len(nums)):
        nums[i], nums[j] = nums[j], nums[i]
        go(i + 1)
        nums[i], nums[j] = nums[j], nums[i]
go(0)
print(res)
# expect:
# [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 2, 1], [3, 1, 2]]
