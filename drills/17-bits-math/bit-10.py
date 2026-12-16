# id: bit-10
# title: bit_count vs bin().count
# section: 17-bits-math
# tags: bit_count, popcount, 3.10
# gotcha: int.bit_count() (3.10+) counts 1 bits directly; it equals bin(x).count('1') for non-negatives.
# why: Number of 1 Bits, Counting Bits, Hamming Distance
x = 0b1011
print(x.bit_count(), bin(x).count('1'))
print((5 ^ 6).bit_count())
# expect:
# 3 3
# 2
