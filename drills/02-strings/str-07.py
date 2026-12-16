# id: str-07
# title: ord and chr
# section: 02-strings
# tags: str, ord, chr
# gotcha: ord('a') is 97 and chr(97) is 'a'; they are exact inverses on single characters.
# why: caesar-style shifts, valid anagram, add strings
print(ord("a"), ord("A"), ord("0"))
print(chr(97), chr(65), chr(48))
print(chr(ord("a") + 2))
# expect:
# 97 65 48
# a A 0
# c
