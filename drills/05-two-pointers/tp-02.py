# id: tp-02
# title: l <= r reuses one element
# section: 05-two-pointers
# tags: two pointers, loop condition
# gotcha: With l <= r the pointers can land on the same index and pair an element with itself.
# why: two sum II, 3sum, container with most water
nums = [1, 3, 4]
target = 6
l, r = 0, len(nums) - 1
while l <= r:
    s = nums[l] + nums[r]
    if s == target:
        print("found", l, r)
        break
    elif s < target:
        l += 1
    else:
        r -= 1
# expect:
# found 1 1
