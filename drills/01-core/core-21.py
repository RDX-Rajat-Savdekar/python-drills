# id: core-21
# title: Ceiling division trick
# section: 01-core
# tags: ceil, floor-division, math
# gotcha: -(-a // b) is ceil(a / b) using only integers, avoiding float rounding on big values.
# why: Koko Eating Bananas, Capacity to Ship Packages, Task Scheduler
import math
a, b = 10, 3
print(math.ceil(a / b))
print(-(-a // b))
print((a + b - 1) // b)
# expect:
# 4
# 4
# 4
