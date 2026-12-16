# id: core-23
# title: abs, pow and the ** operator
# section: 01-core
# tags: abs, pow, power
# gotcha: pow(a, b, m) does modular exponentiation fast, and ** with a negative exponent returns a float.
# why: Pow(x, n), Happy Number, Sum of Absolute Differences
print(abs(-7), abs(-2.5))
print(2 ** 10, 2 ** -1)
print(pow(2, 10, 1000))
print(10 ** 9 + 7)
# expect:
# 7 2.5
# 1024 0.5
# 24
# 1000000007
