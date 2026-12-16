# id: str-04
# title: split() with and without arguments
# section: 02-strings
# tags: str, split, whitespace
# gotcha: split() with no argument collapses runs of whitespace; split(' ') keeps empty strings.
# why: reverse words in a string, length of last word, decode string
s = "  hi   there  "
print(s.split())
print(s.split(" "))
print("a,b,,c".split(","))
print("a,b,c".split(",", 1))
# expect:
# ['hi', 'there']
# ['', '', 'hi', '', '', 'there', '', '']
# ['a', 'b', '', 'c']
# ['a', 'b,c']
