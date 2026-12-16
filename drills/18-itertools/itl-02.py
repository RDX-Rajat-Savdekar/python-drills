# id: itl-02
# title: accumulate with max or initial
# section: 18-itertools
# tags: accumulate, func, initial
# gotcha: Pass a function (max, operator.mul) as the second arg; initial= (3.8+) prepends a start value.
# why: Trapping Rain Water, Best Time to Buy and Sell Stock, Product of Array Except Self
from itertools import accumulate
h = [1, 3, 2, 5]
print(list(accumulate(h, max)))
print(list(accumulate(h, initial=10)))
# expect:
# [1, 3, 3, 5]
# [10, 11, 14, 16, 21]
