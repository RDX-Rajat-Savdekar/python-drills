# id: tp-14
# title: Window length is r-l+1
# section: 05-two-pointers
# tags: window, off-by-one, slicing
# gotcha: Both ends are inclusive, so the length is r - l + 1 and the slice is nums[l:r+1].
# why: longest substring without repeating, minimum window substring, max consecutive ones
nums = [5, 6, 7, 8, 9]
l, r = 1, 3
print(r - l + 1, r - l)
print(nums[l:r + 1], nums[l:r])
# expect:
# 3 2
# [6, 7, 8] [6, 7]
