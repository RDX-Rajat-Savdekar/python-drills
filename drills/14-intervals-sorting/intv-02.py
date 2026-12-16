# id: intv-02
# title: sort() returns None
# section: 14-intervals-sorting
# tags: sort vs sorted, None, in place
# gotcha: list.sort() mutates and returns None. sorted() returns a new list and leaves the original alone.
# why: merge intervals, any sort-then-use problem
nums = [3, 1, 2]
print(nums.sort())
print(nums)
print(sorted([3, 1, 2], reverse=True))
# expect:
# None
# [1, 2, 3]
# [3, 2, 1]
