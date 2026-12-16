# id: tp-04
# title: Skip duplicates after a match
# section: 05-two-pointers
# tags: two pointers, duplicates
# gotcha: After recording a pair, move both pointers, then skip repeats of the new left value.
# why: 3sum, 4sum, two sum II unique pairs
nums = [1, 1, 2, 3, 3, 4, 5]
l, r, pairs = 0, len(nums) - 1, []
while l < r:
    s = nums[l] + nums[r]
    if s < 6: l += 1
    elif s > 6: r -= 1
    else:
        pairs.append((nums[l], nums[r])); l += 1; r -= 1
        while l < r and nums[l] == nums[l - 1]: l += 1
print(pairs)
# expect:
# [(1, 5), (2, 4), (3, 3)]
