# id: bit-13
# title: Add without +: loop with mask
# section: 17-bits-math
# tags: xor, carry, mask
# gotcha: XOR adds without carry; (a & b) << 1 is the carry. Masking stops negatives looping forever.
# why: Sum of Two Integers
# level: extra
a, b = 5, 3
MASK = 0xFFFFFFFF
while b:
    a, b = (a ^ b) & MASK, ((a & b) << 1) & MASK
print(a)
# expect:
# 8
