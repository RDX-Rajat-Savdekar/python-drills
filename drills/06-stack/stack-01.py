# id: stack-01
# title: List as a stack
# section: 06-stack
# tags: list, append, pop, peek
# gotcha: append pushes, pop() removes the last item, and stack[-1] peeks without removing.
# why: valid parentheses, min stack, baseball game
stack = []
stack.append(1)
stack.append(2)
stack.append(3)
print(stack.pop(), stack[-1], stack)
print(len(stack), bool(stack))
# expect:
# 3 2 [1, 2]
# 2 True
