# id: stack-11
# title: Next greater element
# section: 06-stack
# tags: monotonic stack, default value
# gotcha: Index left on the stack never found a greater value. Pre-fill the answers with -1.
# why: next greater element I, next greater element II
nums = [4, 5, 2, 10, 8]
res = [-1] * len(nums)
stack = []
for i, x in enumerate(nums):
    while stack and nums[stack[-1]] < x:
        res[stack.pop()] = x
    stack.append(i)
print(res, stack)
# expect:
# [5, 10, 10, -1, -1] [3, 4]
