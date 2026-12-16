# id: stack-13
# title: Increasing stack and sentinel
# section: 06-stack
# tags: monotonic stack, sentinel, width
# gotcha: Pop first, then read stack[-1] for the left edge. Appending a 0 height flushes the stack.
# why: largest rectangle in histogram, maximal rectangle
heights = [2, 1, 5, 6, 2, 3]
stack, best = [], 0
for i, h in enumerate(heights + [0]):
    while stack and heights[stack[-1]] > h:
        height = heights[stack.pop()]
        width = i - (stack[-1] if stack else -1) - 1
        best = max(best, height * width)
    stack.append(i)
print(best)
# expect:
# 10
