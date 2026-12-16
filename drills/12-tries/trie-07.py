# id: trie-07
# title: defaultdict trie
# section: 12-tries
# tags: trie, defaultdict
# gotcha: Looking up a missing key with defaultdict CREATES it, so a search can silently grow the trie.
# why: implement trie, word search II
from collections import defaultdict

def make():
    return defaultdict(make)

root = make()
root["a"]["b"]
print(list(root), list(root["a"]))
"z" in root
print("z" in root)
root["z"]
print("z" in root)
# expect:
# ['a'] ['b']
# False
# True
