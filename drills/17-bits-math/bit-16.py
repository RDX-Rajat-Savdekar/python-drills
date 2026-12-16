# id: bit-16
# title: math.comb and factorial
# section: 17-bits-math
# tags: math, comb, factorial
# gotcha: math.comb(n, k) is exact big-int n choose k; avoid n! / (k! * (n-k)!) with / which gives a float.
# why: Unique Paths, Pascal's Triangle, Counting combinations
import math
print(math.comb(5, 2), math.factorial(5))
print(math.comb(4 + 3, 3))
# expect:
# 10 120
# 35
