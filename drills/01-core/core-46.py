# id: core-46
# title: Slicing basics
# section: 01-core
# tags: slice, list, str
# gotcha: s[a:b] takes indexes a up to but NOT including b; both parts are optional.
# why: Valid Palindrome, Longest Common Prefix, Rotate Array
s = [0, 1, 2, 3, 4]
print(s[1:3])
print(s[:2], s[3:])
print(s[-2:], s[:-1])
print("hello"[1:4])
# expect:
# [1, 2]
# [0, 1] [3, 4]
# [3, 4] [0, 1, 2, 3]
# ell
