# id: str-31
# title: Char arithmetic: Caesar shift with modulo
# section: 02-strings
# tags: str, ord, chr, modulo
# gotcha: Wrap with % 26 after subtracting ord('a'), then add it back, or the shift runs past 'z'.
# why: decrypt string, shifting letters, rotate characters
# level: extra
shift = 3
out = ""
for c in "xyz":
    out += chr((ord(c) - ord("a") + shift) % 26 + ord("a"))
print(out)
# expect:
# abc
