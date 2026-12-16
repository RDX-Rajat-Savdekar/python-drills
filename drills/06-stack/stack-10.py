# id: stack-10
# title: RPN division: int(a / b)
# section: 06-stack
# tags: division, truncation, floor
# gotcha: // floors toward minus infinity. RPN wants truncation toward zero, so use int(a / b).
# why: evaluate reverse polish notation, basic calculator II
a, b = -7, 2
print(a // b, int(a / b))
print(7 // 2, int(7 / 2))
print(-7 % 2, 7 % -2)
# expect:
# -4 -3
# 3 3
# 1 -1
