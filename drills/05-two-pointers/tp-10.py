# id: tp-10
# title: Stale tail after remove-element
# section: 05-two-pointers
# tags: write pointer, in-place
# gotcha: Slots at index w and beyond keep old values. Judges only look at nums[:w], so print that.
# why: remove element, remove duplicates II
nums = [3, 2, 2, 3]
val = 3
w = 0
for x in nums:
    if x != val:
        nums[w] = x
        w += 1
print(w, nums, nums[:w])
# expect:
# 2 [2, 2, 2, 3] [2, 2]
