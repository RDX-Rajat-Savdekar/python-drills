# id: core-37
# title: range with a negative step
# section: 01-core
# tags: range, step, reverse
# gotcha: To count down use range(start, stop, -1); stop is still excluded, so go to -1 to include 0.
# why: Reverse String, Product of Array Except Self, Climbing Stairs DP
print(list(range(5, 0, -1)))
print(list(range(4, -1, -1)))
print(list(range(0, 5, -1)))
for i in range(len("abc") - 1, -1, -1):
    print(i, end=" ")
# expect:
# [5, 4, 3, 2, 1]
# [4, 3, 2, 1, 0]
# []
# 2 1 0 
