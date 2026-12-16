# id: str-26
# title: in, membership and substring test
# section: 02-strings
# tags: str, in, substring
# gotcha: x in s on a string tests for a SUBSTRING, not just one character; the empty string is always in.
# why: valid parentheses, implement strStr, repeated substring pattern
s = "hello"
print("ell" in s, "el" in s, "le" in s)
print("" in s, "hello!" in s)
print("a" not in s)
# expect:
# True True False
# True False
# True
