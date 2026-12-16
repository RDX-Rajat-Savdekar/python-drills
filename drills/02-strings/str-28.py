# id: str-28
# title: Splitting into characters and lines
# section: 02-strings
# tags: str, list, splitlines
# gotcha: list(s) gives characters; splitlines handles \\n without the trailing empty string split('\\n') leaves.
# why: string compression, encode and decode strings, rotate string
print(list("abc"))
text = "a\nb\n"
print(text.split("\n"), text.splitlines())
print(list(map(int, "123")))
# expect:
# ['a', 'b', 'c']
# ['a', 'b', ''] ['a', 'b']
# [1, 2, 3]
