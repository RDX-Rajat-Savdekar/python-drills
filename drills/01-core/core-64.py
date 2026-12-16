# id: core-64
# title: Mutable default argument trap
# section: 01-core
# tags: default-argument, mutable, function
# gotcha: A default value is built once when def runs, so a default [] is shared by every call.
# why: Backtracking helpers, DFS with result lists, LLD constructors
def bad(x, acc=[]):
    acc.append(x)
    return acc
def good(x, acc=None):
    acc = [] if acc is None else acc
    acc.append(x)
    return acc
print(bad(1), bad(2))
print(good(1), good(2))
# expect:
# [1, 2] [1, 2]
# [1] [2]
