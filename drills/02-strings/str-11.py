# id: str-11
# title: find vs index
# section: 02-strings
# tags: str, find, index, ValueError
# gotcha: find returns -1 when absent but index raises ValueError; -1 is also a valid-looking index.
# why: find the index of first occurrence (strStr), implement strStr, repeated substring
s = "banana"
print(s.find("na"), s.find("na", 3), s.rfind("na"))
print(s.find("x"))
try:
    s.index("x")
except ValueError as e:
    print("ValueError", e)
# expect:
# 2 4 4
# -1
# ValueError substring not found
