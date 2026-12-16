# id: stack-02
# title: pop from an empty list
# section: 06-stack
# tags: IndexError, empty check
# gotcha: pop() and stack[-1] on an empty list raise IndexError. Check truthiness first.
# why: valid parentheses, evaluate RPN, simplify path
stack = []
try:
    stack.pop()
except IndexError as e:
    print("IndexError", e)
if stack:
    print(stack[-1])
else:
    print("empty")
# expect:
# IndexError pop from empty list
# empty
