# id: str-05
# title: strip, lstrip, rstrip
# section: 02-strings
# tags: str, strip
# gotcha: strip() with no argument removes whitespace; with an argument it removes any of those characters, not a prefix.
# why: reverse words, valid number, simplify path
s = "  hello \n"
print(repr(s.strip()), repr(s.lstrip()), repr(s.rstrip()))
print("xxhixx".strip("x"))
print("abcba".strip("ab"))
# expect:
# 'hello' 'hello \n' '  hello'
# hi
# c
