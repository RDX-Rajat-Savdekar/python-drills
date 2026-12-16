# id: core-25
# title: Floats are approximate
# section: 01-core
# tags: float, precision, isclose
# gotcha: 0.1 + 0.2 != 0.3 in binary floating point; compare with a tolerance, or avoid floats.
# why: Sqrt(x), Pow(x, n), anything averaging numbers
import math
print(0.1 + 0.2 == 0.3)
print(0.1 + 0.2)
print(math.isclose(0.1 + 0.2, 0.3))
print(abs(0.1 + 0.2 - 0.3) < 1e-9)
# expect:
# False
# 0.30000000000000004
# True
# True
