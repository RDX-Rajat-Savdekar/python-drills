# id: str-08
# title: Letter index with ord(c) - ord('a')
# section: 02-strings
# tags: str, ord, index, alphabet
# gotcha: ord(c) - ord('a') maps 'a'..'z' to 0..25; it breaks for uppercase and digits.
# why: valid anagram, group anagrams, ransom note
for c in "adz":
    print(c, ord(c) - ord("a"))
print(chr(ord("a") + 25))
print("B", ord("B") - ord("a"))
# expect:
# a 0
# d 3
# z 25
# z
# B -31
