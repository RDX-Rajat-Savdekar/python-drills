# id: tp-08
# title: Write pointer: dedupe sorted list
# section: 05-two-pointers
# tags: write pointer, in-place
# gotcha: Read with r, write at w, and the answer is the prefix nums[:w]. The tail is stale.
# why: remove duplicates from sorted array, remove duplicates II
nums = [1, 1, 2, 2, 3]
w = 1
for r in range(1, len(nums)):
    if nums[r] != nums[w - 1]:
        nums[w] = nums[r]
        w += 1
print(w, nums[:w])
# expect:
# 3 [1, 2, 3]
