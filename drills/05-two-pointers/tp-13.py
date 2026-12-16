# id: tp-13
# title: Fast and slow on an array
# section: 05-two-pointers
# tags: fast slow, floyd, cycle
# gotcha: Treat nums[i] as a next pointer. Slow steps once, fast twice, then restart one from 0.
# why: find the duplicate number, linked list cycle
nums = [1, 3, 4, 2, 2]
slow = fast = 0
while True:
    slow, fast = nums[slow], nums[nums[fast]]
    if slow == fast: break
slow = 0
while slow != fast:
    slow, fast = nums[slow], nums[fast]
print(slow)
# expect:
# 2
