# id: trie-02
# title: Insert with setdefault and root
# section: 12-tries
# tags: trie, setdefault, root
# gotcha: Keep root separate and walk with node. If you reassign root, the trie is lost.
# why: implement trie, replace words, longest word in dictionary
root = {}
for word in ["to", "tea"]:
    node = root
    for ch in word:
        node = node.setdefault(ch, {})
    node["$"] = True
print(root)
# expect:
# {'t': {'o': {'$': True}, 'e': {'a': {'$': True}}}}
