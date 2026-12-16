# id: bit-11
# title: Negatives have infinite sign bits
# section: 17-bits-math
# tags: negative, two's complement, bin
# gotcha: bin(-5) is "-0b101", not two's complement; Python ints have no fixed width.
# why: Sum of Two Integers, Reverse Integer
print(bin(-5))
print(~5, -5 >> 1)
print(-5 & 0xFF)
# expect:
# -0b101
# -6 -3
# 251
