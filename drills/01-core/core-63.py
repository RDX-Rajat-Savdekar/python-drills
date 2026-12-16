# id: core-63
# title: Star args in calls
# section: 01-core
# tags: args, star, call, unpack
# gotcha: f(*lst) spreads a list into positional arguments and f(**d) spreads a dict into keywords.
# why: Rotate Image (zip(*m)), Merge K Lists, print(*items)
nums = [1, 2, 3]
print(*nums)
print(max(*nums), min(nums))
def area(w, h):
    return w * h
print(area(*[2, 3]), area(**{"w": 4, "h": 5}))
# expect:
# 1 2 3
# 3 1
# 6 20
