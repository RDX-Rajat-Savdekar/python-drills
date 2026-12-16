# id: bit-22
# title: Python ints never overflow
# section: 17-bits-math
# tags: big int, overflow, inf
# gotcha: No 32-bit overflow in Python; LeetCode "return 0 on overflow" needs an explicit range check.
# why: Reverse Integer, String to Integer (atoi), Multiply Strings
x = 2**31
print(x, x * x * x)
print(-2**31 <= x <= 2**31 - 1)
# expect:
# 2147483648 9903520314283042199192993792
# False
