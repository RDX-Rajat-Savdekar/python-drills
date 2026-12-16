# id: bit-15
# title: math.gcd and math.lcm
# section: 17-bits-math
# tags: math, gcd, lcm
# gotcha: lcm(a, b) = a * b // gcd(a, b); math.lcm exists in 3.9+ and both accept several args.
# why: Water and Jug Problem, Fraction to Recurring Decimal, Reduce fractions
import math
print(math.gcd(12, 18), math.lcm(4, 6))
print(math.gcd(12, 18, 30), math.lcm(2, 3, 4))
# expect:
# 6 12
# 6 12
