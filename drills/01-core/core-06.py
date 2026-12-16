# id: core-06
# title: Mutating through a function
# section: 01-core
# tags: alias, function, mutation
# gotcha: A function gets a reference: mutating the argument changes the caller's object, rebinding it does not.
# why: DFS with a shared result list, Subsets, Permutations
def grow(lst):
    lst.append(0)

def swap_out(lst):
    lst = [99]

nums = [1]
grow(nums)
swap_out(nums)
print(nums)
# expect:
# [1, 0]
