# id: trie-08
# title: Count words per prefix
# section: 12-tries
# tags: trie, counter, prefix count
# gotcha: Increment a count on every node you pass, including the last one, to count words by prefix.
# why: map sum pairs, prefix and suffix search, search suggestions system
root = {}
for word in ["ab", "abc", "b"]:
    node = root
    for ch in word:
        node = node.setdefault(ch, {"#": 0})
        node["#"] += 1
print(root["a"]["#"], root["a"]["b"]["#"], root["b"]["#"])
# expect:
# 2 2 1
