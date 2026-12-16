# id: core-18
# title: int() truncates toward zero
# section: 01-core
# tags: int, truncation, floor-division
# gotcha: int(x) cuts toward zero while // floors, so they disagree for negatives: int(-7 / 2) is -3.
# why: Reverse Integer, Divide Two Integers, Evaluate Reverse Polish Notation
print(int(-3.9), int(3.9))
print(int(-7 / 2), -7 // 2)
print(int("42") + 1)
# expect:
# -3 3
# -3 -4
# 43
