# id: stack-09
# title: RPN: pop b first, then a
# section: 06-stack
# tags: stack, operand order, RPN
# gotcha: The first pop is the RIGHT operand. For a - b you pop b, then a.
# why: evaluate reverse polish notation, basic calculator
tokens = ["10", "2", "8", "*", "+", "3", "-"]
stack = []
for t in tokens:
    if t in ("+", "-", "*"):
        b = stack.pop(); a = stack.pop()
        stack.append(a + b if t == "+" else a - b if t == "-" else a * b)
    else:
        stack.append(int(t))
print(stack)
# expect:
# [23]
