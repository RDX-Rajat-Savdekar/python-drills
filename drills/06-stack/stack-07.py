# id: stack-07
# title: Stack of tuples
# section: 06-stack
# tags: tuple, count, replace top
# gotcha: Tuples are immutable, so bump a count by assigning a new tuple to stack[-1].
# why: remove all adjacent duplicates II, online stock span, decode string
s, k = "abbbaac", 3
stack = []
for ch in s:
    if stack and stack[-1][0] == ch:
        stack[-1] = (ch, stack[-1][1] + 1)
    else:
        stack.append((ch, 1))
    if stack[-1][1] == k: stack.pop()
print("".join(c * n for c, n in stack))
# expect:
# c
