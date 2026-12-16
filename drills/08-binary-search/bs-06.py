# id: bs-06
# title: mid must be an integer
# section: 08-binary-search
# tags: floor division, TypeError
# gotcha: (lo + hi) / 2 gives a float and indexing with it raises TypeError. Use //.
# why: binary search, any binary search problem
nums = [1, 3, 5, 7]
lo, hi = 0, 3
mid = (lo + hi) / 2
print(mid)
try:
    print(nums[mid])
except TypeError as e:
    print("TypeError")
print((lo + hi) // 2)
# expect:
# 1.5
# TypeError
# 1
