# id: dp-09
# title: Rolling two variables
# section: 16-dp
# tags: space optimisation, rolling
# gotcha: Update both variables in ONE tuple assignment; two separate lines overwrite a value too early.
# why: House Robber, Climbing Stairs, Min Cost Climbing Stairs
nums = [2, 7, 9, 3, 1]
prev, cur = 0, 0
for x in nums:
    prev, cur = cur, max(cur, prev + x)
print(cur)
# expect:
# 12
