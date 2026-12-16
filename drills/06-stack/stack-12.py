# id: stack-12
# title: Monotonic stack stores indices
# section: 06-stack
# tags: monotonic stack, indices, distance
# gotcha: Push indices, not values. You compare nums[stack[-1]] and get the distance as i - j.
# why: daily temperatures, online stock span
temps = [73, 74, 75, 71, 69, 72, 76, 73]
ans = [0] * len(temps)
stack = []
for i, t in enumerate(temps):
    while stack and temps[stack[-1]] < t:
        j = stack.pop()
        ans[j] = i - j
    stack.append(i)
print(ans)
# expect:
# [1, 1, 4, 2, 1, 1, 0, 0]
