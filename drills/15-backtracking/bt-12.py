# id: bt-12
# title: Dedupe permutations with sorted used
# section: 15-backtracking
# tags: permutations II, used list, duplicates
# gotcha: Skip a duplicate value if its twin is unused. That forces equal values to be taken in order.
# why: permutations II
nums, path, used, res = [1, 1, 2], [], [False] * 3, []
def go():
    if len(path) == 3:
        res.append(path[:])
        return
    for i in range(3):
        if used[i] or (i and nums[i] == nums[i - 1] and not used[i - 1]):
            continue
        used[i] = True; path.append(nums[i])
        go()
        used[i] = False; path.pop()
go()
print(res)
# expect:
# [[1, 1, 2], [1, 2, 1], [2, 1, 1]]
