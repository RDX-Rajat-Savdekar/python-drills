# id: trie-06
# title: Search vs prefix check
# section: 12-tries
# tags: trie, search, startswith
# gotcha: A word that is only a prefix of stored words is NOT found by search.
# why: implement trie, longest common prefix
root = {}
node = root
for ch in "apple":
    node = node.setdefault(ch, {})
node["$"] = True
def walk(s):
    n = root
    for ch in s:
        if ch not in n:
            return None
        n = n[ch]
    return n
print("$" in (walk("app") or {}), walk("app") is not None)
# expect:
# False True
