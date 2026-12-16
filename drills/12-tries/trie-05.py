# id: trie-05
# title: Insert, search, startswith
# section: 12-tries
# tags: trie, insert, search, startswith
# gotcha: search needs is_end to be True at the last node. startswith only needs the path to exist.
# why: implement trie (prefix tree), design add and search words
class TrieNode:
    def __init__(self):
        self.children, self.is_end = {}, False

class Trie:
    def __init__(self):
        self.root = TrieNode()
    def insert(self, word):
        node = self.root
        for ch in word:
            node = node.children.setdefault(ch, TrieNode())
        node.is_end = True
    def walk(self, s):
        node = self.root
        for ch in s:
            node = node.children.get(ch)
            if not node:
                return None
        return node

t = Trie()
t.insert("apple")
print(bool(t.walk("apple") and t.walk("apple").is_end))
print(bool(t.walk("app") and t.walk("app").is_end), t.walk("app") is not None)
# expect:
# True
# False True
