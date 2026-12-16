# id: str-18
# title: Reverse a string
# section: 02-strings
# tags: str, reversed, slice
# gotcha: reversed(s) is an iterator, not a string; use s[::-1] or ''.join(reversed(s)).
# why: reverse string, valid palindrome, reverse words
s = "abc"
print(s[::-1])
print("".join(reversed(s)))
r = reversed(s)
print(r == "cba", type(r).__name__)
print(list(r))
# expect:
# cba
# cba
# False reversed
# ['c', 'b', 'a']
