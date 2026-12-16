# id: bit-07
# title: Set, clear, toggle bit i
# section: 17-bits-math
# tags: set bit, clear bit, toggle
# gotcha: Set with | (1 << i), clear with & ~(1 << i), toggle with ^ (1 << i).
# why: Subsets (bitmask), Reverse Bits, Maximum Product of Word Lengths
x = 0b1010
print(bin(x | (1 << 0)))
print(bin(x & ~(1 << 1)))
print(bin(x ^ (1 << 3)))
# expect:
# 0b1011
# 0b1000
# 0b10
