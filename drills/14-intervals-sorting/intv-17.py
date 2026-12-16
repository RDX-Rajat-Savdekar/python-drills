# id: intv-17
# title: Insert interval skeleton
# section: 14-intervals-sorting
# tags: insert interval, three phases, sorted input
# gotcha: Three phases: copy intervals ending before the new one, merge the overlaps, copy the rest.
# why: insert interval
iv, new = [[1, 2], [3, 5], [6, 7], [8, 10]], [4, 8]
out, i = [], 0
while i < len(iv) and iv[i][1] < new[0]:
    out.append(iv[i]); i += 1
while i < len(iv) and iv[i][0] <= new[1]:
    new = [min(new[0], iv[i][0]), max(new[1], iv[i][1])]; i += 1
out.append(new)
out += iv[i:]
print(out)
# expect:
# [[1, 2], [3, 10]]
