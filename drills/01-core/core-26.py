# id: core-26
# title: Ints never overflow
# section: 01-core
# tags: int, big-int, overflow
# gotcha: Python ints grow as needed, so there is no overflow; code that checks 2**31 limits must do so by hand.
# why: Reverse Integer, Multiply Strings, Factorial Trailing Zeroes
big = 2 ** 100
print(big)
print(big * big > big)
print(len(str(2 ** 100)))
print(2 ** 31 - 1)
# expect:
# 1267650600228229401496703205376
# True
# 31
# 2147483647
