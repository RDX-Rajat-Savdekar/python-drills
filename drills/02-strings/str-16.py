# id: str-16
# title: sorted(s) returns a list
# section: 02-strings
# tags: str, sorted, list
# gotcha: sorted on a string gives a LIST of characters, not a string; join it to get a string back.
# why: valid anagram, group anagrams, sort characters by frequency
s = "cab"
r = sorted(s)
print(r)
print(r == "abc", "".join(r) == "abc")
print(sorted("bca", reverse=True))
# expect:
# ['a', 'b', 'c']
# False True
# ['c', 'b', 'a']
