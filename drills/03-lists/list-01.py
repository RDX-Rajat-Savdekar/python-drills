# id: list-01
# title: append and pop at the end
# section: 03-lists
# tags: list, append, pop, O(1)
# gotcha: append and pop() at the end are O(1); pop() on an empty list raises IndexError.
# why: valid parentheses, min stack, evaluate RPN
a = [1, 2]
a.append(3)
print(a, a.pop(), a)
b = []
try:
    b.pop()
except IndexError as e:
    print("IndexError", e)
# expect:
# [1, 2] 3 [1, 2]
# IndexError pop from empty list
