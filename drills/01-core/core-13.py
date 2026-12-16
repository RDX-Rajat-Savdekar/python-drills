# id: core-13
# title: Truthy and falsy values
# section: 01-core
# tags: truthiness, bool
# gotcha: Empty containers, 0, 0.0, '' and None are falsy; the string '0' and the list [0] are truthy.
# why: Valid Parentheses (while stack), Binary Tree BFS (while queue)
print(bool([]), bool({}), bool(""), bool(set()))
print(bool(0), bool(0.0), bool(None))
print(bool([0]), bool("0"), bool(" "), bool(-1))
# expect:
# False False False False
# False False False
# True True True True
