# id: core-02
# title: Rebinding vs mutating
# section: 01-core
# tags: names, alias, rebinding
# gotcha: b = something rebinds the name b only; it never changes the object a still points to.
# why: Reverse Linked List, swapping variables, function parameters
a = [1, 2]
b = a
b = [9]
print(a)
print(b)
# expect:
# [1, 2]
# [9]
