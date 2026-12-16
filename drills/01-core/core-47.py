# id: core-47
# title: Negative indexes and steps
# section: 01-core
# tags: slice, negative, step
# gotcha: s[::-1] reverses, s[::2] takes every second item, and s[a:b:-1] walks backwards so needs a > b.
# why: Reverse String, Valid Palindrome, Rotate Array
s = "abcde"
print(s[-1], s[-2])
print(s[::-1])
print(s[::2])
print(s[3:0:-1])
print(s[0:3:-1] == "")
# expect:
# e d
# edcba
# ace
# dcb
# True
