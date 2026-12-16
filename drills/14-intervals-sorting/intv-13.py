# id: intv-13
# title: Comparator with cmp_to_key
# section: 14-intervals-sorting
# tags: functools, cmp_to_key, comparator
# gotcha: A comparator returns negative, zero or positive. cmp_to_key wraps it into a key function.
# why: largest number, custom sort order
from functools import cmp_to_key
def cmp(a, b):
    return -1 if a + b > b + a else 1
nums = ["3", "30", "34", "5", "9"]
nums.sort(key=cmp_to_key(cmp))
print("".join(nums))
# expect:
# 9534330
