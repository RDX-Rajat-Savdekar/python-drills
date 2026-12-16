# id: list-20
# title: sort with key
# section: 03-lists
# tags: list, sort, key, lambda
# gotcha: key= receives each item and returns what to compare by; it is not a comparison between two items.
# why: merge intervals, k closest points, sort characters by frequency
words = ["ccc", "a", "bb"]
words.sort(key=len)
print(words)
print(sorted(["b", "a", "c"], key=lambda w: -ord(w)))
print(sorted([-3, 2, -1], key=abs))
# expect:
# ['a', 'bb', 'ccc']
# ['c', 'b', 'a']
# [-1, 2, -3]
