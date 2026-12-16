# id: stack-15
# title: Skeleton: stack as undo
# section: 06-stack
# tags: stack, skeleton, adjacent duplicates
# gotcha: Push each char unless it cancels the top. Whatever remains in the stack is the answer.
# why: remove all adjacent duplicates, backspace string compare, make the string great
s = "abbaca"
stack = []
for ch in s:
    if stack and stack[-1] == ch:
        stack.pop()
    else:
        stack.append(ch)
print("".join(stack))
# expect:
# ca
