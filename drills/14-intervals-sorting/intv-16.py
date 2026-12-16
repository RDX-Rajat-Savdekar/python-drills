# id: intv-16
# title: Merge intervals skeleton
# section: 14-intervals-sorting
# tags: merge intervals, sort, last element
# gotcha: Compare with out[-1]. Merge by extending its end with max, not by assigning blindly.
# why: merge intervals, employee free time
iv = sorted([[1, 4], [2, 3], [6, 8], [4, 5]])
out = [iv[0]]
for s, e in iv[1:]:
    if s <= out[-1][1]:
        out[-1][1] = max(out[-1][1], e)
    else:
        out.append([s, e])
print(out)
# expect:
# [[1, 5], [6, 8]]
