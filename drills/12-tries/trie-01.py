# id: trie-01
# title: A trie as nested dicts
# section: 12-tries
# tags: trie, dict, nested
# gotcha: Each dict level is one letter. Walking a word means indexing one dict per character.
# why: implement trie, design add and search words, word search II
root = {}
node = root
for ch in "cat":
    node = node.setdefault(ch, {})
print(root)
# expect:
# {'c': {'a': {'t': {}}}}
