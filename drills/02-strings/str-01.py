# id: str-01
# title: Strings are immutable
# section: 02-strings
# tags: str, immutable, TypeError
# gotcha: You cannot assign to s[i]; every 'change' builds a brand new string.
# why: reverse string, valid palindrome, any in-place-looking string task
s = "cat"
try:
    s[0] = "b"
except TypeError as e:
    print("TypeError", e)
t = "b" + s[1:]
print(s, t)
# expect:
# TypeError 'str' object does not support item assignment
# cat bat
