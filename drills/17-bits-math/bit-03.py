# id: bit-03
# title: &
# section: 17-bits-math
# tags: ^ basics
# gotcha: & keeps bits set in BOTH, | keeps bits set in EITHER, ^ keeps bits that DIFFER.
# why: Single Number, Sum of Two Integers, Missing Number
a, b = 0b1100, 0b1010
print(bin(a & b))
print(bin(a | b))
print(bin(a ^ b))
# expect:
# 0b1000
# 0b1110
# 0b110
