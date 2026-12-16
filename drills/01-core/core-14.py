# id: core-14
# title: if not lst checks emptiness
# section: 01-core
# tags: truthiness, empty, idiom
# gotcha: Use 'if lst' or 'if not lst' to test emptiness; it works for list, dict, set, str, deque.
# why: Valid Parentheses, Min Stack, BFS queue loops
stack = []
if not stack:
    print("empty")
stack.append(1)
while stack:
    print(stack.pop())
print(bool(stack))
# expect:
# empty
# 1
# False
