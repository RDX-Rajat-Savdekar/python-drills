# id: bit-18
# title: pow(a, b, mod)
# section: 17-bits-math
# tags: pow, modular exponent
# gotcha: pow(a, b, m) is fast modular exponentiation; (a ** b) % m builds the huge number first.
# why: Pow(x, n), Count Good Numbers, Modular answers
print(pow(2, 10, 1000))
print(pow(3, 200, 7))
print(pow(3, -1, 7))
# expect:
# 24
# 2
# 5
