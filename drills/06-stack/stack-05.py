# id: stack-05
# title: Leftover openers mean invalid
# section: 06-stack
# tags: stack, final check
# gotcha: Surviving the loop is not enough. Unclosed openers stay in the stack, so test it is empty.
# why: valid parentheses, minimum add to make parentheses valid
s = "(()"
stack = []
for ch in s:
    if ch == "(":
        stack.append(ch)
    elif stack:
        stack.pop()
print(stack, len(stack) == 0)
# expect:
# ['('] False
