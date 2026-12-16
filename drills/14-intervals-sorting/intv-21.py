# id: intv-21
# title: Removals needed for no overlap
# section: 14-intervals-sorting
# tags: greedy, count removals, intervals
# gotcha: Sort by end. When a start is before the kept end, drop this interval and count a removal.
# why: non-overlapping intervals
iv = sorted([[1, 2], [2, 3], [3, 4], [1, 3]], key=lambda x: x[1])
end, removed = iv[0][1], 0
for s, e in iv[1:]:
    if s < end:
        removed += 1
    else:
        end = e
print(removed)
# expect:
# 1
