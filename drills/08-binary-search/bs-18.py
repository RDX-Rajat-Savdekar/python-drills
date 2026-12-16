# id: bs-18
# title: Ceiling division without math
# section: 08-binary-search
# tags: ceil, floor division
# gotcha: -(-a // b) is ceil(a / b) with integers only. Avoid float ceil for large numbers.
# why: koko eating bananas, capacity to ship packages, split array
import math
a, b = 7, 2
print(-(-a // b), (a + b - 1) // b, math.ceil(a / b))
print(a // b, a / b)
# expect:
# 4 4 4
# 3 3.5
