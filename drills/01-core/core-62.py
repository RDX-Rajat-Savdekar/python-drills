# id: core-62
# title: Returning several values
# section: 01-core
# tags: function, return, tuple
# gotcha: return a, b returns ONE tuple; the caller unpacks it into names.
# why: Min and Max, Diameter of a Tree helpers, Best Time to Buy and Sell Stock
def lo_hi(nums):
    return min(nums), max(nums)

r = lo_hi([4, 1, 9])
print(r, type(r).__name__)
lo, hi = lo_hi([4, 1, 9])
print(lo, hi)
# expect:
# (1, 9) tuple
# 1 9
