# id: hash-22
# title: Counter arithmetic
# section: 04-hashing
# tags: Counter, +, -, &, |
# gotcha: Counter - Counter drops counts that fall to zero or below; & is the minimum, | the maximum.
# why: ransom note, minimum window substring, intersection of two arrays II
from collections import Counter
a, b = Counter("aabbc"), Counter("abd")
print(a + b)
print(a - b)
print(a & b)
print(b - a)
# expect:
# Counter({'a': 3, 'b': 3, 'c': 1, 'd': 1})
# Counter({'a': 1, 'b': 1, 'c': 1})
# Counter({'a': 1, 'b': 1})
# Counter({'d': 1})
