# id: stack-03
# title: Guard the peek
# section: 06-stack
# tags: and short-circuit, empty check
# gotcha: Write stack and stack[-1] == x to guard the peek, but an empty stack makes it return [], not False.
# why: daily temperatures, remove adjacent duplicates, asteroid collision
stack = []
ch = "a"
print(stack and stack[-1] == ch)
print(bool(stack and stack[-1] == ch))
stack.append("a")
print(stack and stack[-1] == ch)
# expect:
# []
# False
# True
