# id: bit-06
# title: Check bit i with shift
# section: 17-bits-math
# tags: test bit, shift, mask
# gotcha: Bit 0 is the rightmost bit, so shift right by i FIRST, then & 1.
# why: Number of 1 Bits, Counting Bits, Reverse Bits
x = 0b1010
print([(x >> i) & 1 for i in range(4)])
print(bool(x & (1 << 3)))
# expect:
# [0, 1, 0, 1]
# True
