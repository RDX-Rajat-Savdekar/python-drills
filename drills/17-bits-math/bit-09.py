# id: bit-09
# title: Isolate lowest bit: x & -x
# section: 17-bits-math
# tags: lowest bit, two's complement
# gotcha: x & -x keeps only the lowest 1 bit, because -x is ~x + 1.
# why: Counting Bits, Single Number III
# level: extra
x = 0b101100
print(bin(x & -x))
print(x & -x)
# expect:
# 0b100
# 4
