# id: intv-22
# title: Sorting only touches the top level
# section: 14-intervals-sorting
# tags: shallow, nested lists, aliasing
# gotcha: sorted() copies the outer list only. The inner lists are shared, so editing them edits both.
# why: merge intervals (mutating inputs)
# level: extra
iv = [[2, 3], [1, 2]]
s = sorted(iv)
s[0][1] = 99
print(iv)
print(s is iv, s[0] is iv[1])
# expect:
# [[2, 3], [1, 99]]
# False True
