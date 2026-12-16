# id: list-18
# title: List as a stack
# section: 03-lists
# tags: list, stack, append, pop
# gotcha: append pushes and pop() pops the last item; peek is a[-1] and the stack is empty when the list is.
# why: valid parentheses, daily temperatures, evaluate RPN
stack = []
for c in "ab":
    stack.append(c)
print(stack[-1], len(stack))
print(stack.pop(), stack.pop())
print(not stack)
# expect:
# b 2
# b a
# True
