# id: core-17
# title: Floor division rounds down
# section: 01-core
# tags: floor-division, negative, modulo
# gotcha: // floors toward minus infinity, so -7 // 2 is -4 (not -3) and -7 % 2 is 1.
# why: Reverse Integer, Divide Two Integers, Pow(x, n)
print(-7 // 2)
print(-7 % 2)
print(7 // -2)
print((-7 // 2) * 2 + (-7 % 2))
# expect:
# -4
# 1
# -4
# -7
