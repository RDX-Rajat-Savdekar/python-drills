# id: str-23
# title: Digits of a number via str
# section: 02-strings
# tags: str, digits, int, map
# gotcha: Use [int(c) for c in str(n)] to get digits; the string route is simple and fast enough.
# why: add digits, plus one, happy number, sum of digits
n = 4096
digits = [int(c) for c in str(n)]
print(digits, sum(digits))
print(int("".join(map(str, digits))) + 1)
print(len(str(n)))
# expect:
# [4, 0, 9, 6] 19
# 4097
# 4
