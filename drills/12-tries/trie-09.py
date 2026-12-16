# id: trie-09
# title: Wildcard search skeleton
# section: 12-tries
# tags: trie, recursion, wildcard
# gotcha: On '.', try every child with recursion. On a letter, follow only that child.
# why: design add and search words data structure, word search II
# level: extra
root = {"c": {"a": {"t": {"$": 1}}, "u": {"p": {"$": 1}}}}
def find(node, w):
    if not w:
        return "$" in node
    if w[0] == ".":
        return any(find(c, w[1:]) for k, c in node.items() if k != "$")
    return w[0] in node and find(node[w[0]], w[1:])
print(find(root, "c.p"), find(root, "c.t"), find(root, "c.n"))
# expect:
# True True False
