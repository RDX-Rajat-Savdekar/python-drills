# id: itl-13
# title: zip_longest
# section: 18-itertools
# tags: zip_longest, fillvalue, unequal lengths
# gotcha: zip stops at the shortest input; zip_longest pads the shorter ones with fillvalue (default None).
# why: Add Two Numbers, Add Binary, Merge Strings Alternately
from itertools import zip_longest
print(list(zip("abc", [1, 2])))
print(list(zip_longest("abc", [1, 2], fillvalue=0)))
# expect:
# [('a', 1), ('b', 2)]
# [('a', 1), ('b', 2), ('c', 0)]
