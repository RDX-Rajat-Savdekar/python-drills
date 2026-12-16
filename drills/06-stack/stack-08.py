# id: stack-08
# title: Min stack with pairs
# section: 06-stack
# tags: min stack, tuples
# gotcha: Push (value, min so far). Popping the pair restores the previous minimum for free.
# why: min stack, max stack
stack = []
for x in [5, 3, 7, 2]:
    m = min(x, stack[-1][1]) if stack else x
    stack.append((x, m))
print(stack[-1])
stack.pop()
print(stack[-1][1])
# expect:
# (2, 2)
# 3
