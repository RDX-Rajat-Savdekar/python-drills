# id: str-15
# title: Repeat a string with * n
# section: 02-strings
# tags: str, repeat, multiply
# gotcha: s * n repeats s; n <= 0 gives the empty string, and you cannot multiply two strings.
# why: zigzag conversion, text justification, pad rows in output
print("ab" * 3)
print(repr("ab" * 0), repr("ab" * -1))
print("-" * 5)
try:
    "a" * "b"
except TypeError:
    print("TypeError")
# expect:
# ababab
# '' ''
# -----
# TypeError
