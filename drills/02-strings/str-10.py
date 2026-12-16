# id: str-10
# title: lower, upper and case checks
# section: 02-strings
# tags: str, lower, upper, islower, isupper
# gotcha: These return new strings and leave the original alone; non-letters pass through unchanged.
# why: valid palindrome, detect capital, reverse vowels
s = "aB3 c"
print(s.lower(), s.upper())
print(s)
print("abc".islower(), "aBc".islower(), "ABC".isupper())
print("hello world".title(), "hello".capitalize())
# expect:
# ab3 c AB3 C
# aB3 c
# True False True
# Hello World Hello
