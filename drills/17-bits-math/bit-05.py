# id: bit-05
# title: << and >> as multiply/divide
# section: 17-bits-math
# tags: shift, power of two
# gotcha: x << k is x * 2**k, x >> k floors x / 2**k; 1 << k is a mask.
# why: Sum of Two Integers, Reverse Bits, Subsets (bitmask)
print(3 << 2, 13 >> 2)
print(1 << 5)
print(-13 >> 2)
# expect:
# 12 3
# 32
# -4
