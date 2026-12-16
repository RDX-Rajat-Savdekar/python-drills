# id: gen-12
# title: yield from delegates
# section: 24-iter-gen-ctx
# tags: yield from, generator, recursion
# gotcha: yield from sub yields each item of sub in turn; the clean way to recurse in generators.
# why: inorder traversal as a generator, flatten nested list
def inorder(t):
    if t:
        yield from inorder(t[0])
        yield t[1]
        yield from inorder(t[2])

tree = ((None, 1, None), 2, (None, 3, None))
print(list(inorder(tree)))
# expect:
# [1, 2, 3]
