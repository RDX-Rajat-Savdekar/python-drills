# id: str-22
# title: int to str and back
# section: 02-strings
# tags: str, int, conversion, ValueError
# gotcha: int('12') parses text, int('1.5') and int('') raise ValueError, and str(int) is the reverse.
# why: string to integer (atoi), add strings, plus one
print(int("12") + 1, str(12) + "1")
print(int("-7"), int(" 42 "))
print(int("101", 2), int("ff", 16))
try:
    int("1.5")
except ValueError as e:
    print("ValueError", e)
# expect:
# 13 121
# -7 42
# 5 255
# ValueError invalid literal for int() with base 10: '1.5'
