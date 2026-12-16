# id: bit-20
# title: Floor division and % with negatives
# section: 17-bits-math
# tags: floor, divmod, negative
# gotcha: // floors toward minus infinity and % takes the divisor's sign; int(a / b) truncates toward zero.
# why: Evaluate Reverse Polish Notation, Divide Two Integers, Reverse Integer
print(-7 // 2, -7 % 3)
print(int(-7 / 2))
print(divmod(-7, 2))
# expect:
# -4 2
# -3
# (-4, 1)
