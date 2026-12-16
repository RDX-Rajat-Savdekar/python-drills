# id: bit-21
# title: Float precision: 0.1 + 0.2
# section: 17-bits-math
# tags: float, isclose, precision
# gotcha: Floats are binary approximations; compare with math.isclose, never ==.
# why: Reading outputs correctly, Fraction problems, Average computations
import math
print(0.1 + 0.2, 0.1 + 0.2 == 0.3)
print(math.isclose(0.1 + 0.2, 0.3))
print(round(0.1 + 0.2, 2))
# expect:
# 0.30000000000000004 False
# True
# 0.3
