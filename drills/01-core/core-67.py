# id: core-67
# title: nonlocal for nested functions
# section: 01-core
# tags: nonlocal, closure, scope
# gotcha: nonlocal lets an inner function rebind a variable of the enclosing function; the usual trick for DFS counters.
# why: Diameter of Binary Tree, Binary Tree Maximum Path Sum, Count Good Nodes
def outer():
    best = 0
    def visit(v):
        nonlocal best
        best = max(best, v)
    for v in [3, 9, 4]:
        visit(v)
    return best

print(outer())
# expect:
# 9
