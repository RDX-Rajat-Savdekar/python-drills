# id: bt-15
# title: Return lists instead of collecting
# section: 15-backtracking
# tags: return value, recursion, list building
# gotcha: A recursive function can return its result lists and build on them, instead of filling an outer list.
# why: subsets, letter combinations
# level: extra
def subsets(nums):
    if not nums:
        return [[]]
    rest = subsets(nums[1:])
    return rest + [[nums[0]] + r for r in rest]
print(subsets([1, 2]))
# expect:
# [[], [2], [1], [1, 2]]
