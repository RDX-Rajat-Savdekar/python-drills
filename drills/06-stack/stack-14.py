# id: stack-14
# title: while-else in asteroid collision
# section: 06-stack
# tags: while else, break, stack
# gotcha: The else block runs only when the loop ended without break, so it decides whether to push.
# why: asteroid collision, car fleet
stack = []
for a in [5, 10, -15]:
    while stack and a < 0 < stack[-1]:
        if stack[-1] < -a:
            stack.pop(); continue
        if stack[-1] == -a: stack.pop()
        break
    else:
        stack.append(a)
print(stack)
# expect:
# [-15]
