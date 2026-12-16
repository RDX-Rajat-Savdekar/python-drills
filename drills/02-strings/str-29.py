# id: str-29
# title: isdigit and signed numbers
# section: 02-strings
# tags: str, isdigit, sign, parsing
# gotcha: '-5'.isdigit() is False because of the minus sign; check s[0] separately when parsing.
# why: string to integer (atoi), valid number, basic calculator
print("5".isdigit(), "-5".isdigit(), "5.0".isdigit())
s = "-123"
sign = -1 if s[0] == "-" else 1
body = s[1:] if s[0] in "+-" else s
print(sign * int(body))
# expect:
# True False False
# -123
