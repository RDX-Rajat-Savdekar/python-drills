# id: list-03
# title: extend vs append vs +
# section: 03-lists
# tags: list, extend, append, concat
# gotcha: append adds ONE item (even a list); extend and += add each item; + builds a new list.
# why: subsets, permutations, merge sorted array, combination sum
a = [1]
a.append([2, 3])
print(a)
b = [1]
b.extend([2, 3])
print(b)
c = [1] + [2, 3]
print(c)
print(b.append(4), b.extend([5]))
# expect:
# [1, [2, 3]]
# [1, 2, 3]
# [1, 2, 3]
# None None
