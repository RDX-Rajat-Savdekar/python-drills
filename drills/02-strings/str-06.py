# id: str-06
# title: join needs strings
# section: 02-strings
# tags: str, join, TypeError
# gotcha: join only accepts strings; map(str, ...) first for numbers. The separator goes between items.
# why: encode and decode strings, string compression, restore IP addresses
print("-".join(["a", "b", "c"]))
print(" ".join("a b c".split()[::-1]))
try:
    print(",".join([1, 2, 3]))
except TypeError as e:
    print("TypeError")
print(",".join(map(str, [1, 2, 3])))
# expect:
# a-b-c
# c b a
# TypeError
# 1,2,3
