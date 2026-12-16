# id: tree-10
# title: Forgetting nonlocal
# section: 11-trees
# tags: nonlocal, UnboundLocalError, trap
# gotcha: Without nonlocal, best = max(best, ...) raises UnboundLocalError because best becomes a local name.
# why: diameter of binary tree, binary tree maximum path sum
# level: extra
def outer():
    best = 0
    def inner(x):
        best = max(best, x)
    try:
        inner(5)
    except UnboundLocalError as e:
        print("UnboundLocalError")
    return best

print(outer())
# expect:
# UnboundLocalError
# 0
