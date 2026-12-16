# id: str-09
# title: Character class tests
# section: 02-strings
# tags: str, isalpha, isdigit, isalnum, isspace
# gotcha: isalnum() is False for spaces and punctuation; all these methods return False on the empty string.
# why: valid palindrome, valid number, string to integer (atoi)
for c in ["a", "7", " ", "_", "!"]:
    print(repr(c), c.isalpha(), c.isdigit(), c.isalnum(), c.isspace())
print("".isalpha(), "".isalnum())
# expect:
# 'a' True False True False
# '7' False True True False
# ' ' False False False True
# '_' False False False False
# '!' False False False False
# False False
