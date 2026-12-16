# id: bit-19
# title: 10**9 + 7 modulus
# section: 17-bits-math
# tags: modulo, big numbers, constant
# gotcha: Write MOD = 10**9 + 7; the literal 1e9 + 7 is a float. Take % MOD after each step.
# why: Count Good Numbers, Number of Dice Rolls, Unique paths counts
MOD = 10**9 + 7
print(MOD, type(MOD).__name__, type(1e9 + 7).__name__)
x = 1
for _ in range(100):
    x = x * 3 % MOD
print(x)
# expect:
# 1000000007 int float
# 886041711
