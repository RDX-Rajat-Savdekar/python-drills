# id: dp-19
# title: Skeleton: top-down vs bottom-up
# section: 16-dp
# tags: skeleton, pattern
# gotcha: Same recurrence both ways: top-down caches by function, bottom-up fills the table in dependency order.
# why: Climbing Stairs, Min Cost Climbing Stairs, House Robber
from functools import cache

@cache
def top(i):
    return 1 if i <= 1 else top(i - 1) + top(i - 2)

dp = [1, 1]
for i in range(2, 6):
    dp.append(dp[-1] + dp[-2])
print(top(5), dp[-1])
# expect:
# 8 8
