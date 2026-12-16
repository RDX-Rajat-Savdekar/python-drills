# id: str-17
# title: Anagram key with sorted + join
# section: 02-strings
# tags: str, sorted, join, anagram, tuple
# gotcha: Anagrams share the same sorted letters; the key must be hashable, so join or tuple it.
# why: valid anagram, group anagrams
a, b = "listen", "silent"
print("".join(sorted(a)))
print("".join(sorted(a)) == "".join(sorted(b)))
print(tuple(sorted("abc")))
# expect:
# eilnst
# True
# ('a', 'b', 'c')
