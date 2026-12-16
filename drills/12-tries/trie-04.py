# id: trie-04
# title: TrieNode class
# section: 12-tries
# tags: trie, TrieNode, class
# gotcha: Give each node its own children dict. A shared default would link every node together.
# why: implement trie, word search II, prefix and suffix search
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False

root = TrieNode()
root.children["a"] = TrieNode()
root.children["a"].is_end = True
print(list(root.children), root.is_end, root.children["a"].is_end)
# expect:
# ['a'] False True
