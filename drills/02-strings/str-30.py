# id: str-30
# title: zfill, ljust, rjust padding
# section: 02-strings
# tags: str, pad, zfill
# gotcha: zfill pads on the left with zeros and respects a leading sign; ljust and rjust pad with spaces.
# why: add binary, multiply strings, text justification
# level: extra
print("7".zfill(3), "-7".zfill(4))
print("ab".ljust(4, ".") + "|", "ab".rjust(4, ".") + "|")
print(bin(5)[2:].zfill(8))
# expect:
# 007 -007
# ab..| ..ab|
# 00000101
