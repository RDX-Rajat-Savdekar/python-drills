# id: core-16
# title: / is float, // is floor
# section: 01-core
# tags: int, float, division
# gotcha: / always returns a float, even for 6 / 3; use // when you need an integer index.
# why: Binary Search (mid), Median of Two Sorted Arrays, Sqrt(x)
print(7 / 2, 6 / 3)
print(7 // 2)
print(type(6 / 3).__name__)
print(7.0 // 2)
# expect:
# 3.5 2.0
# 3
# float
# 3.0
