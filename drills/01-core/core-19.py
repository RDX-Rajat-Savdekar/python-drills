# id: core-19
# title: divmod gives quotient and remainder
# section: 01-core
# tags: divmod, modulo, tuple
# gotcha: divmod(a, b) returns (a // b, a % b) in one step, with the same floor rules for negatives.
# why: Add Two Numbers (carry), Integer to Roman, Rotate Array
print(divmod(17, 5))
q, r = divmod(17, 5)
print(q, r)
print(divmod(-17, 5))
carry, digit = divmod(8 + 7, 10)
print(carry, digit)
# expect:
# (3, 2)
# 3 2
# (-4, 3)
# 1 5
