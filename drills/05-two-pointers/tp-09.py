# id: tp-09
# title: Write pointer: move zeroes
# section: 05-two-pointers
# tags: write pointer, in-place, slice assign
# gotcha: Copy non-zeros forward with w, then fill the rest with zeros using slice assignment.
# why: move zeroes, sort colors
nums = [0, 1, 0, 3, 12]
w = 0
for x in nums:
    if x != 0:
        nums[w] = x
        w += 1
nums[w:] = [0] * (len(nums) - w)
print(nums)
# expect:
# [1, 3, 12, 0, 0]
