# id: trie-03
# title: End marker '$'
# section: 12-tries
# tags: trie, end marker, search
# gotcha: Reaching the end of a word is not enough. Check the '$' marker, or prefixes look like words.
# why: implement trie, add and search words, longest word in dictionary
root = {"t": {"o": {"$": True}}}
word = "to"
node = root
for ch in word:
    node = node.get(ch, {})
print("$" in node)
print("$" in root["t"])
# expect:
# True
# False
