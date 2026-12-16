# id: core-04
# title: Ints and strings are immutable
# section: 01-core
# tags: immutable, int, str
# gotcha: Immutable values cannot change in place: y += 1 builds a new int and rebinds y, leaving x alone.
# why: Counting loops, string building, Valid Palindrome
x = 5
y = x
y += 1
s = "hi"
t = s
t += "!"
print(x, y)
print(s, t)
# expect:
# 5 6
# hi hi!
