# id: bt-05
# title: Permutations with a used set
# section: 15-backtracking
# tags: permutations, used set, un-choose
# gotcha: Permutations may use any unused element. Remove from used after the recursive call, like pop.
# why: permutations
nums, path, used, res = [1, 2, 3], [], set(), []
def go():
    if len(path) == len(nums):
        res.append(path[:])
        return
    for i in range(len(nums)):
        if i in used:
            continue
        used.add(i); path.append(nums[i])
        go()
        used.remove(i); path.pop()
go()
print(len(res), res[0], res[-1])
# expect:
# 6 [1, 2, 3] [3, 2, 1]
