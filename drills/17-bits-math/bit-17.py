# id: bit-17
# title: math.isqrt vs ** 0.5
# section: 17-bits-math
# tags: isqrt, float, perfect square
# gotcha: x ** 0.5 is a float and can be off for big numbers; isqrt(x) is the exact integer floor root.
# why: Valid Perfect Square, Sqrt(x), Perfect Squares
import math
n = 10**30 - 1
print(math.isqrt(n))
print(int(n ** 0.5))
print(math.isqrt(36) ** 2 == 36)
# expect:
# 999999999999999
# 1000000000000000
# True
