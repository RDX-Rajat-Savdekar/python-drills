# id: bit-01
# title: bin() and format(x, 'b')
# section: 17-bits-math
# tags: bin, format, binary string
# gotcha: bin() keeps a "0b" prefix; use format(x, 'b') or bin(x)[2:] for bare digits.
# why: Number of 1 Bits, Counting Bits, Reverse Bits
x = 10
print(bin(x))
print(format(x, 'b'))
print(format(x, '08b'))
# expect:
# 0b1010
# 1010
# 00001010
