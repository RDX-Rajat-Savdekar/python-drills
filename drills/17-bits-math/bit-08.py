# id: bit-08
# title: Clear lowest bit: x & (x-1)
# section: 17-bits-math
# tags: Kernighan, clear lowest bit, power of two
# gotcha: x & (x - 1) drops the lowest 1 bit; a power of two becomes 0.
# why: Number of 1 Bits, Power of Two, Counting Bits
x = 0b101100
print(bin(x & (x - 1)))
print(8 & 7 == 0, 6 & 5 == 0)
# expect:
# 0b101000
# True False
