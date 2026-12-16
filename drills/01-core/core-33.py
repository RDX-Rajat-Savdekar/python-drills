# id: core-33
# title: Swap order trap with indexes
# section: 01-core
# tags: swap, evaluation-order, assignment
# gotcha: The right side is computed first, then targets are assigned left to right, so early ones affect later ones.
# why: Reverse Linked List, Reorder List, Rotate Array
i, nums = 0, [10, 20, 30]
i, nums[i] = 2, 99
print(i, nums)
i, nums = 0, [10, 20, 30]
nums[i], i = 99, 2
print(i, nums)
# expect:
# 2 [10, 20, 99]
# 2 [99, 20, 30]
