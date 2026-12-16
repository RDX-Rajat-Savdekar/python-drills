# id: bit-12
# title: Mask with 0xFFFFFFFF
# section: 17-bits-math
# tags: mask, 32-bit, sign bit
# gotcha: AND with 0xFFFFFFFF to act like a 32-bit unsigned int, and convert back if bit 31 is set.
# why: Sum of Two Integers, Reverse Bits, Number of 1 Bits
MASK = 0xFFFFFFFF
x = -1 & MASK
print(x)
back = ~(x ^ MASK) if x > 0x7FFFFFFF else x
print(back)
# expect:
# 4294967295
# -1
