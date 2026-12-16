# id: str-03
# title: Slicing strings
# section: 02-strings
# tags: str, slice, step
# gotcha: Slices never raise IndexError; s[a:b] stops before b and out-of-range ends are clamped.
# why: valid palindrome, longest palindromic substring, reverse string
s = "abcdef"
print(s[1:4], s[:2], s[4:], s[-2:])
print(s[::2], s[::-1])
print(s[2:100], repr(s[10:]))
# expect:
# bcd ab ef ef
# ace fedcba
# cdef ''
