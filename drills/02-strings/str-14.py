# id: str-14
# title: replace returns a new string
# section: 02-strings
# tags: str, replace, immutable
# gotcha: replace never edits in place and replaces every match unless you pass a count.
# why: defanging an IP address, remove outer parentheses, simplify path
s = "a.b.c"
print(s.replace(".", "[.]"))
print(s.replace(".", "", 1))
print(s)
print("aaa".replace("aa", "b"))
# expect:
# a[.]b[.]c
# ab.c
# a.b.c
# ba
