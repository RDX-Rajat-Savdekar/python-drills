# id: trie-10
# title: Collect all words under a prefix
# section: 12-tries
# tags: trie, DFS, autocomplete
# gotcha: Walk to the prefix node first, then DFS below it, passing the letters so far.
# why: search suggestions system, design search autocomplete system
# level: extra
root = {"a": {"b": {"$": 1, "c": {"$": 1}}}, "z": {"$": 1}}
node = root["a"]["b"]
out = []
def dfs(n, sofar):
    for k, c in sorted(n.items()):
        if k == "$":
            out.append(sofar)
        else:
            dfs(c, sofar + k)
dfs(node, "ab")
print(out)
# expect:
# ['ab', 'abc']
