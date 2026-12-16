# id: bit-02
# title: Parsing binary: int(s, 2)
# section: 17-bits-math
# tags: int, base, parse
# gotcha: int("101", 2) parses a binary string; a plain int("101") is the number one hundred one.
# why: Add Binary, Reverse Bits
s = "101"
print(int(s, 2), int(s))
print(int("0b101", 2))
# expect:
# 5 101
# 5
